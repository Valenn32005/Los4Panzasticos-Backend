"""Crear relacion N 1 entre pokemones y egg_group

Revision ID: 16418657fd2f
Revises: e2442ea3602c
Create Date: 2024-11-03 16:05:15.871712

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '16418657fd2f'
down_revision: Union[str, None] = 'e2442ea3602c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_egg_group_1', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_egg_group_1', 'egg_group', ['id_egg_group_1'], ['id_egg'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_egg_group_1', type_ = 'foreignkey')
        batch_op.drop_column('id_egg_group_1')
