"""Crear primer relacion N 1 entre pokemones y clases

Revision ID: 8c5d2d0e564c
Revises: cccb56395dc7
Create Date: 2024-11-04 10:56:51.450829

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8c5d2d0e564c'
down_revision: Union[str, None] = 'cccb56395dc7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_clase_1', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_clases_1', 'clases', ['id_clase_1'], ['id_clase'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_clases_1', type_= 'foreignkey')
        batch_op.drop_column('id_clase_1')
