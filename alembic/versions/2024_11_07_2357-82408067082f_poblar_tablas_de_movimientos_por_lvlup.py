"""Poblar tablas de movimientos por lvlup

Revision ID: 82408067082f
Revises: e2037ed4e06e
Create Date: 2024-11-07 23:57:52.706934

"""
from typing import Sequence, Union
from seeds.seed_moves_lvlup import seed_movimientos_lvlup
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '82408067082f'
down_revision: Union[str, None] = 'e2037ed4e06e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_movimientos_lvlup()


def downgrade() -> None:
    op.execute("DELETE FROM pokemones_mov_lvlup")
