"""add email column to users (required)

Revision ID: 7f3a9c4b1e22
Revises:
Create Date: 2026-05-15 10:00:00
"""
from alembic import op
import sqlalchemy as sa


revision = "7f3a9c4b1e22"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column("email", sa.String(length=255), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)


def downgrade() -> None:
    pass
