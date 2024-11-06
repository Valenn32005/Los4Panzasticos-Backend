"""creacion tabla pokemon_equipo

Revision ID: e5dac52883c4
Revises: ef78d8a60c8c
Create Date: 2024-11-05 00:12:30.234652

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e5dac52883c4'
down_revision: Union[str, None] = 'ef78d8a60c8c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       "pokemon_equipo",
       sa.Column('id_pokemon_equipo', sa.Integer,autoincrement=True, primary_key=True))
   
def downgrade() -> None:
    op.drop_table('pokemon_equipo')