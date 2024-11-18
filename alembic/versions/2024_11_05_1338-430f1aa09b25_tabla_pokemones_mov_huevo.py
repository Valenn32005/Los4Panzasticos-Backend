"""TABLA pokemones_mov_huevo

Revision ID: 430f1aa09b25
Revises: 169736fafcb5
Create Date: 2024-11-05 13:38:21.915495

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '430f1aa09b25'
down_revision: Union[str, None] = '169736fafcb5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.create_table(
       'pokemones_mov_huevo',
       sa.Column('id_pokemon', sa.Integer, primary_key=True, nullable=False),
       sa.Column('id_movimiento', sa.Integer, primary_key=True, nullable=False),
   )     
    
def downgrade() -> None:
    op.drop_table('pokemon_mov_huevo')