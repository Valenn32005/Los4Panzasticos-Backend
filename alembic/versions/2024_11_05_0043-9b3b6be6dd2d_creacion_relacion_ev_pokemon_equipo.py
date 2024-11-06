"""creacion relacion ev pokemon_equipo

Revision ID: 9b3b6be6dd2d
Revises: fd23fc3dfadb
Create Date: 2024-11-05 00:43:40.202889

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9b3b6be6dd2d'
down_revision: Union[str, None] = 'fd23fc3dfadb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.add_column(sa.Column('id_ev', sa.Integer, nullable=False))
        batch_op.create_foreign_key('fk_pokemon_equipo_ev', 'ev', ['id_ev'], ['id_EV'])

def downgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.drop_constraint('fk_pokemon_equipo_ev', type_='foreignkey')
        batch_op.drop_column('id_ev')
