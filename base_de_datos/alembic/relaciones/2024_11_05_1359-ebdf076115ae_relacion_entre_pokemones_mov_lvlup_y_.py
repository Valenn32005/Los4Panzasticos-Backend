"""relacion entre pokemones_mov_lvlup y movimientos

Revision ID: ebdf076115ae
Revises: 8690e557b9ce
Create Date: 2024-11-05 13:59:22.154844

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ebdf076115ae'
down_revision: Union[str, None] = '8690e557b9ce'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones_mov_lvlup') as batch_op:
        batch_op.add_column(sa.Column('id_movimiento', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_moves', 'movimientos', ['id_movimiento'], ['id_movimiento'])

def downgrade() -> None:
    with op.batch_alter_table('pokemones_mov_lvlup') as batch_op:
        batch_op.drop_constraint('fk_pokemones_moves', type_ = 'foreignkey')
        batch_op.drop_column('id_movimiento')