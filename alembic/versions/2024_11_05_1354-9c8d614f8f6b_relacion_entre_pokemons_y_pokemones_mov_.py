"""relacion entre pokemons y pokemones_mov_maquina

Revision ID: 9c8d614f8f6b
Revises: 0135fff76ab4
Create Date: 2024-11-05 13:54:46.575071

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9c8d614f8f6b'
down_revision: Union[str, None] = '0135fff76ab4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones_mov_maquina') as batch_op:
        batch_op.create_foreign_key('fk_pokemones_movs_maquina', 'pokemones', ['id_pokemon'], ['id_pokemon'])
        batch_op.create_foreign_key('fk_movimientos_maquina_pok', 'movimientos', ['id_movimiento'], ['id_movimiento'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_movs_maquina', type= 'foreignkey')
        batch_op.drop_constraint('fk_movimientos_maquina_pok', type= 'foreignkey')