"""Crear segunda relacion N 1 entre pokemones y clases

Revision ID: 369921317d48
Revises: 8c5d2d0e564c
Create Date: 2024-11-04 10:56:59.821305

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '369921317d48'
down_revision: Union[str, None] = '8c5d2d0e564c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_clase_2', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_clases_2', 'clases', ['id_clase_2'], ['id_clase'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_clases_2', type_= 'foreignkey')
        batch_op.drop_column('id_clase_2')
