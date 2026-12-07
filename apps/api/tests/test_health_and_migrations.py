"""Tests for foundation API configuration, liveness, readiness, and Alembic migrations."""

from pathlib import Path

import pytest
from alembic.config import Config
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy import text

from alembic import command
from app.config import Settings
from app.db import create_db_engine
from app.main import create_app

API_ROOT = Path(__file__).resolve().parent.parent
ALEMBIC_INI = API_ROOT / "alembic.ini"


def make_alembic_config(database_url: str) -> Config:
    """Build an Alembic Config pointing at the target database URL."""
    cfg = Config(str(ALEMBIC_INI))
    cfg.set_main_option("script_location", str(API_ROOT / "alembic"))
    cfg.set_main_option("sqlalchemy.url", database_url)
    return cfg


def test_settings_reject_non_paper_mode() -> None:
    """Only EXECUTION_MODE=paper is permitted in SEAI-001."""
    with pytest.raises(ValidationError):
        Settings(execution_mode="live", database_url="sqlite:///unused.db")


def test_liveness_returns_200_even_with_unreachable_db() -> None:
    """Liveness must not depend on database availability."""
    settings = Settings(
        database_url="postgresql+psycopg://invalid:invalid@127.0.0.1:59999/nonexistent",
        alembic_ini_path=ALEMBIC_INI,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "sm-equityai-api",
        "mode": "paper",
    }


def test_readiness_returns_503_when_db_unavailable() -> None:
    """Readiness must return 503 when database is unreachable."""
    settings = Settings(
        database_url="postgresql+psycopg://invalid:invalid@127.0.0.1:59999/nonexistent",
        alembic_ini_path=ALEMBIC_INI,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 503
    body = response.json()
    assert body["status"] == "not_ready"
    assert body["database"] == "unavailable"


def test_readiness_returns_503_when_unmigrated_or_incompatible(tmp_path: Path) -> None:
    """Readiness must return 503 when schema is uninitialized or revision mismatches."""
    db_file = tmp_path / "readiness.db"
    db_url = f"sqlite:///{db_file}"
    settings = Settings(database_url=db_url, alembic_ini_path=ALEMBIC_INI)
    app = create_app(settings)

    with TestClient(app) as client:
        unmigrated = client.get("/health/ready")
        assert unmigrated.status_code == 503
        assert unmigrated.json()["schema"] == "uninitialized"

    engine = create_db_engine(db_url)
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE alembic_version (version_num VARCHAR(32) NOT NULL)"))
        conn.execute(text("INSERT INTO alembic_version (version_num) VALUES ('wrong_rev')"))
    engine.dispose()

    with TestClient(app) as client:
        incompatible = client.get("/health/ready")
        assert incompatible.status_code == 503
        assert incompatible.json()["schema"] == "incompatible"
        assert incompatible.json()["current_revision"] == "wrong_rev"


def test_readiness_returns_503_when_baseline_table_missing(tmp_path: Path) -> None:
    """Readiness must return 503 if alembic_version matches head but baseline table is absent."""
    db_file = tmp_path / "missing_table.db"
    db_url = f"sqlite:///{db_file}"
    engine = create_db_engine(db_url)
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE alembic_version (version_num VARCHAR(32) NOT NULL)"))
        conn.execute(text("INSERT INTO alembic_version (version_num) VALUES ('0001_baseline')"))
    engine.dispose()

    settings = Settings(database_url=db_url, alembic_ini_path=ALEMBIC_INI)
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json()["schema"] == "incompatible"


def test_alembic_migration_repeatability_and_readiness_200(tmp_path: Path) -> None:
    """Alembic upgrade head is repeatable, downgradeable, and yields 200 readiness."""
    db_file = tmp_path / "migrated.db"
    db_url = f"sqlite:///{db_file}"
    cfg = make_alembic_config(db_url)

    command.upgrade(cfg, "head")
    command.upgrade(cfg, "head")
    command.downgrade(cfg, "base")
    command.upgrade(cfg, "head")

    settings = Settings(database_url=db_url, alembic_ini_path=ALEMBIC_INI)
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ready"
    assert body["mode"] == "paper"
    assert body["database"] == "connected"
    assert body["schema"] == "compatible"
    assert body["current_revision"] == "0001_baseline"
    assert body["expected_revision"] == "0001_baseline"
