"""creacion relacion pokemons pokemon_equipo

Revision ID: b7fca8139c36
Revises: d93133f3dc1e
Create Date: 2024-11-05 13:41:29.563275

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7fca8139c36'
down_revision: Union[str, None] = 'd93133f3dc1e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.add_column(sa.Column('id_pokemon_base', sa.Integer, nullable=False))
        batch_op.create_foreign_key('fk_pokemon_equipo_pokemon_base', 'pokemones', ['id_pokemon_base'], ['id_pokemon'])

def downgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.drop_constraint('fk_pokemon_equipo_pokemon_base', type_='foreignkey')
        batch_op.drop_column('id_pokemon_base')
