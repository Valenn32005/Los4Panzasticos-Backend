"""Poblar tablas de movimientos

Revision ID: cd246fd8ee74
Revises: 06b4744116f5
Create Date: 2024-11-07 23:30:45.375291

"""
from typing import Sequence, Union
from seeds.seed_moves import seed_movimientos
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cd246fd8ee74'
down_revision: Union[str, None] = '06b4744116f5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_movimientos()


def downgrade() -> None:
    op.execute("DELETE FROM movimientos")
