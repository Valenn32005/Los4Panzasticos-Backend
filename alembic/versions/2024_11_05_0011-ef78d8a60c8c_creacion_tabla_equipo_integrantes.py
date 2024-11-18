"""creacion tabla equipo_integrantes

Revision ID: ef78d8a60c8c
Revises: c13a088a96a2
Create Date: 2024-11-05 00:11:53.991618

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef78d8a60c8c'
down_revision: Union[str, None] = 'c13a088a96a2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       "equipo_integrantes",
       sa.Column('id_pokemon_equipo', sa.Integer,primary_key=True, nullable=False),
       sa.Column('id_equipo', sa.Integer, primary_key=True),
   )
def downgrade() -> None:
    op.drop_table('equipo_integrantes')