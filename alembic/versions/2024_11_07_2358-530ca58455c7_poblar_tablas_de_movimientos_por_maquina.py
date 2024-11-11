"""Poblar tablas de movimientos por maquina

Revision ID: 530ca58455c7
Revises: 82408067082f
Create Date: 2024-11-07 23:58:05.190158

"""
from typing import Sequence, Union
from seeds.seed_moves_tm import seed_movimientos_maquina
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '530ca58455c7'
down_revision: Union[str, None] = '82408067082f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_movimientos_maquina()


def downgrade() -> None:
    op.execute("DELETE FROM pokemones_mov_maquina")
