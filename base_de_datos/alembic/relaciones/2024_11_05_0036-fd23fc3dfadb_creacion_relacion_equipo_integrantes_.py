"""creacion relacion equipo_integrantes pokemon_equipo

Revision ID: fd23fc3dfadb
Revises: 1efc88a94f93
Create Date: 2024-11-05 00:36:38.771136

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fd23fc3dfadb'
down_revision: Union[str, None] = '1efc88a94f93'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('equipo_integrantes') as batch_op:
        batch_op.add_column(sa.Column('id_pokemon_equipo', sa.Integer, nullable=False))
        batch_op.create_foreign_key('fk_equipo_integrantes_pokemon_equipo', 'pokemon_equipo', ['id_pokemon_equipo'], ['id_pokemon_equipo'])

def downgrade() -> None:
    with op.batch_alter_table('equipo_integrantes') as batch_op:
        batch_op.drop_constraint('fk_equipo_integrantes_pokemon_equipo', type_='foreignkey')
        batch_op.drop_column('id_pokemon_equipo')

