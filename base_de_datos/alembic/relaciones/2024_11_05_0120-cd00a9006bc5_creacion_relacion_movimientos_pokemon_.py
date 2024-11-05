"""creacion relacion movimientos pokemon_equipo

Revision ID: cd00a9006bc5
Revises: e2f7db426a7d
Create Date: 2024-11-05 01:20:14.167652

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cd00a9006bc5'
down_revision: Union[str, None] = 'e2f7db426a7d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.add_column(sa.Column('id_movimiento_1', sa.Integer, nullable=True))
        batch_op.add_column(sa.Column('id_movimiento_2', sa.Integer, nullable=True))
        batch_op.add_column(sa.Column('id_movimiento_3', sa.Integer, nullable=True))
        batch_op.add_column(sa.Column('id_movimiento_4', sa.Integer, nullable=True))
        batch_op.create_foreign_key('fk_pokemon_equipo_movimiento_1', 'movimientos', ['id_movimiento_1'], ['id_movimiento'])
        batch_op.create_foreign_key('fk_pokemon_equipo_movimiento_2', 'movimientos', ['id_movimiento_2'], ['id_movimiento'])
        batch_op.create_foreign_key('fk_pokemon_equipo_movimiento_3', 'movimientos', ['id_movimiento_3'], ['id_movimiento'])
        batch_op.create_foreign_key('fk_pokemon_equipo_movimiento_4', 'movimientos', ['id_movimiento_4'], ['id_movimiento'])

def downgrade() -> None:
    with op.batch_alter_table('pokemon_equipo') as batch_op:
        batch_op.drop_constraint('fk_pokemon_equipo_movimiento_1', type_='foreignkey')
        batch_op.drop_constraint('fk_pokemon_equipo_movimiento_2', type_='foreignkey')
        batch_op.drop_constraint('fk_pokemon_equipo_movimiento_3', type_='foreignkey')
        batch_op.drop_constraint('fk_pokemon_equipo_movimiento_4', type_='foreignkey')
        batch_op.drop_column('id_movimiento_1')
        batch_op.drop_column('id_movimiento_2')
        batch_op.drop_column('id_movimiento_3')
        batch_op.drop_column('id_movimiento_4')
