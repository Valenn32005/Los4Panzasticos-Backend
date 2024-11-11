"""Poblar tabla naturalezas

Revision ID: 18279c1d48d9
Revises: 519e2a1d4385
Create Date: 2024-11-07 16:07:56.073205

"""
from typing import Sequence, Union
from seeds.seed_natures import seed_naturalezas
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '18279c1d48d9'
down_revision: Union[str, None] = '519e2a1d4385'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_naturalezas()


def downgrade() -> None:
    op.execute("DELETE FROM naturalezas")
