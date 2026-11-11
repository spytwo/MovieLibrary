"""add gin index to films.title end pg_trgm

Revision ID: dbfd26b9c9d4
Revises: a60a7d4892ab
Create Date: 2025-09-08 14:35:16.134829

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "dbfd26b9c9d4"
down_revision: str | Sequence[str] | None = "a60a7d4892ab"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""


def downgrade() -> None:
    """Downgrade schema."""
