"""relacion entre pokemones_mov_huevo y movimientos

Revision ID: 8690e557b9ce
Revises: 9c8d614f8f6b
Create Date: 2024-11-05 13:56:16.465839

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8690e557b9ce'
down_revision: Union[str, None] = '9c8d614f8f6b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones_mov_huevo') as batch_op:
        batch_op.add_column(sa.Column('id_movimiento', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_moves', 'movimientos', ['id_movimiento'], ['id_movimiento'])

def downgrade() -> None:
    with op.batch_alter_table('pokemones_mov_huevo') as batch_op:
        batch_op.drop_constraint('fk_pokemones_moves', type_ = 'foreignkey')
        batch_op.drop_column('id_movimiento')