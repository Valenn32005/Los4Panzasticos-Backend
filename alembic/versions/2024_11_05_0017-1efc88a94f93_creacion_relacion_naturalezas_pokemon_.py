"""creacion relacion naturalezas pokemon_equipo 

Revision ID: 1efc88a94f93
Revises: 5eec535f148b
Create Date: 2024-11-05 00:17:36.824977

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1efc88a94f93'
down_revision: Union[str, None] = '5eec535f148b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.add_column(sa.Column('id_naturaleza', sa.Integer))
        batch_op.create_foreign_key('fk_pokemon_equipo_naturaleza', 'naturalezas', ['id_naturaleza'], ['id_naturalezas'])

def downgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.drop_constraint('fk_pokemon_equipo_naturaleza', type_='foreignkey')
        batch_op.drop_column('id_naturaleza')
