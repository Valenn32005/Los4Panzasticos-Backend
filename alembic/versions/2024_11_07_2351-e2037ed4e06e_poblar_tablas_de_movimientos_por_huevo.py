"""Poblar tablas de movimientos por huevo

Revision ID: e2037ed4e06e
Revises: cd246fd8ee74
Create Date: 2024-11-07 23:51:22.502362

"""
from typing import Sequence, Union
from seeds.seed_moves_egg import seed_movimientos_huevo
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e2037ed4e06e'
down_revision: Union[str, None] = 'cd246fd8ee74'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_movimientos_huevo()


def downgrade() -> None:
    op.execute("DELETE FROM pokemones_mov_huevo")
