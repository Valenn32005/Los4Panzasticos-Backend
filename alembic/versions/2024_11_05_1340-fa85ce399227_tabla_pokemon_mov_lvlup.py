"""TABLA pokemon_mov_lvlup

Revision ID: fa85ce399227
Revises: 430f1aa09b25
Create Date: 2024-11-05 13:40:56.638004

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fa85ce399227'
down_revision: Union[str, None] = '430f1aa09b25'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.create_table(
       'pokemones_mov_lvlup',
       sa.Column('id_pokemon', sa.Integer, primary_key=True, nullable=False),
       sa.Column('id_movimiento', sa.Integer, primary_key=True, nullable=False),
   )    
    
def downgrade() -> None:
    op.drop_table('pokemon_mov_lvlup')
    