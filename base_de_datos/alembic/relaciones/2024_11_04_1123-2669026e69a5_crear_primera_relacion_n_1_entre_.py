"""Crear primera relacion N 1 entre pokemones y habilidades

Revision ID: 2669026e69a5
Revises: 369921317d48
Create Date: 2024-11-04 11:23:45.142994

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2669026e69a5'
down_revision: Union[str, None] = '369921317d48'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_habilidad_1', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_habilidades_1', 'habilidades', ['id_habilidad_1'], ['id_habilidad'])



def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_habilidades_1', type_= 'foreignkey')
        batch_op.drop_column('id_habilidad_1')
