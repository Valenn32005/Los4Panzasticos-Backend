"""creacion tabla EV

Revision ID: c13a088a96a2
Revises: 4b58cb14615b
Create Date: 2024-11-05 00:11:29.413173

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c13a088a96a2'
down_revision: Union[str, None] = '4b58cb14615b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       "ev",
       sa.Column('id_EV', sa.Integer,sa.ForeignKey("pokemon_equipo.id_EV"), primary_key=True),
       sa.Column('hp', sa.Integer, nullable=False),
       sa.Column('attack', sa.Integer, nullable=False),
       sa.Column('defence', sa.Integer, nullable=True),
       sa.Column('special-attack', sa.Integer, nullable=True),
       sa.Column('special-defense', sa.Integer, nullable=True),
       sa.Column('speed', sa.Integer, nullable=False),
   )
def downgrade() -> None:
    op.drop_table("ev")