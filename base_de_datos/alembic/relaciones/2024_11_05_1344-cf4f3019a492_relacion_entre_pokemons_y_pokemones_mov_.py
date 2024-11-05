"""relacion entre pokemons y pokemones_mov_huevo

Revision ID: cf4f3019a492
Revises: b7fca8139c36
Create Date: 2024-11-05 13:44:49.540671

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cf4f3019a492'
down_revision: Union[str, None] = 'b7fca8139c36'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_pokemon', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_move_huevo', 'pokemones_mov_huevo', ['id_pokemon'], ['id_pokemon'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_move_huevo', type_ = 'foreignkey')
        batch_op.drop_column('id_pokemon')