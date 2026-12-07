"""Baseline foundation schema.

Revision ID: 0001_baseline
Revises:
Create Date: 2026-12-07 00:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "0001_baseline"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Create foundation_state baseline table and seed initial paper-mode metadata."""
    op.create_table(
        "foundation_state",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("component", sa.String(length=64), nullable=False),
        sa.Column("execution_mode", sa.String(length=32), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("component"),
    )
    op.execute(
        sa.text(
            "INSERT INTO foundation_state (component, execution_mode) "
            "VALUES ('api-foundation', 'paper')"
        )
    )


def downgrade() -> None:
    """Drop foundation_state baseline table."""
    op.drop_table("foundation_state")
