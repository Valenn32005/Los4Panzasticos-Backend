"""relacion entre pokemons y pokemones_mov_lvlup

Revision ID: 0135fff76ab4
Revises: cf4f3019a492
Create Date: 2024-11-05 13:50:41.126045

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0135fff76ab4'
down_revision: Union[str, None] = 'cf4f3019a492'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones_mov_lvlup') as batch_op:
        batch_op.create_foreign_key('fk_pokemones_movs_lvlup', 'pokemones', ['id_pokemon'], ['id_pokemon'])
        batch_op.create_foreign_key('fk_movimientos_lvlup_pok', 'movimientos', ['id_movimiento'], ['id_movimiento'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_movs_lvlup', type= 'foreignkey')
        batch_op.drop_constraint('fk_movimientos_lvlup_pok', type= 'foreignkey')