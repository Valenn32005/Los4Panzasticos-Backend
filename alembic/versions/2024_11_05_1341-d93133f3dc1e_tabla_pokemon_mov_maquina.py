"""TABLA pokemon_mov_maquina

Revision ID: d93133f3dc1e
Revises: fa85ce399227
Create Date: 2024-11-05 13:41:11.863017

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd93133f3dc1e'
down_revision: Union[str, None] = 'fa85ce399227'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.create_table(
       'pokemones_mov_maquina',
       sa.Column('id_pokemon', sa.Integer, primary_key=True, nullable=False),
       sa.Column('id_movimiento', sa.Integer, primary_key=True, nullable=False),
   )    
    
def downgrade() -> None:
    op.drop_table('pokemon_mov_maquina')


