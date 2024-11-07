"""Crear relacion 1 1 entre pokemones y estadisticas

Revision ID: b79b06da0965
Revises: eae16472a576
Create Date: 2024-11-04 12:37:13.646938

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b79b06da0965'
down_revision: Union[str, None] = 'eae16472a576'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_estadisticas', sa.Integer, autoincrement=True))
        batch_op.create_foreign_key('fk_pokemones_estadisticas', 'estadisticas', ['id_estadisticas'], ['id_stats'])

def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_estadisticas', type_= 'foreignkey')
        batch_op.drop_column('id_estadisticas')
