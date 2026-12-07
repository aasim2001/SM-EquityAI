"""Database connectivity and Alembic schema-compatibility readiness checks."""

from dataclasses import dataclass
from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory
from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError


@dataclass(frozen=True)
class ReadinessResult:
    """Structured result of database and schema readiness evaluation."""

    ready: bool
    database: str
    schema: str
    expected_revision: str | None
    current_revision: str | None
    detail: str | None = None


def get_expected_alembic_revision(alembic_ini_path: Path) -> str:
    """Resolve the expected Alembic head revision from alembic.ini."""
    config = Config(str(alembic_ini_path))
    script_location = config.get_main_option("script_location")
    if script_location and not Path(script_location).is_absolute():
        config.set_main_option("script_location", str(alembic_ini_path.parent / script_location))
    script = ScriptDirectory.from_config(config)
    head = script.get_current_head()
    if head is None:
        raise RuntimeError("No Alembic head revision found.")
    return head


def check_readiness(engine: Engine, alembic_ini_path: Path) -> ReadinessResult:
    """Verify PostgreSQL connectivity, Alembic revision match, and baseline table."""
    try:
        expected_revision = get_expected_alembic_revision(alembic_ini_path)
    except Exception as exc:  # pragma: no cover - configuration error safeguard
        return ReadinessResult(
            ready=False,
            database="unknown",
            schema="config_error",
            expected_revision=None,
            current_revision=None,
            detail=f"Failed to resolve Alembic head revision: {exc}",
        )

    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            inspector = inspect(conn)
            has_alembic_table = inspector.has_table("alembic_version")
            has_foundation_table = inspector.has_table("foundation_state")

            if not has_alembic_table:
                return ReadinessResult(
                    ready=False,
                    database="connected",
                    schema="uninitialized",
                    expected_revision=expected_revision,
                    current_revision=None,
                    detail="alembic_version table is missing.",
                )

            rows = conn.execute(text("SELECT version_num FROM alembic_version")).scalars().all()
            current_revision = rows[0] if len(rows) == 1 else None

            if current_revision != expected_revision:
                return ReadinessResult(
                    ready=False,
                    database="connected",
                    schema="incompatible",
                    expected_revision=expected_revision,
                    current_revision=current_revision,
                    detail="Database Alembic revision does not match expected head.",
                )

            if not has_foundation_table:
                return ReadinessResult(
                    ready=False,
                    database="connected",
                    schema="incompatible",
                    expected_revision=expected_revision,
                    current_revision=current_revision,
                    detail="Expected baseline table 'foundation_state' is missing.",
                )

            return ReadinessResult(
                ready=True,
                database="connected",
                schema="compatible",
                expected_revision=expected_revision,
                current_revision=current_revision,
            )
    except SQLAlchemyError as exc:
        return ReadinessResult(
            ready=False,
            database="unavailable",
            schema="unknown",
            expected_revision=expected_revision,
            current_revision=None,
            detail=type(exc).__name__,
        )
