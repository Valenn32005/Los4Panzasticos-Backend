"""Crear segunda relacion N 1 entre pokemones y egg_group

Revision ID: cccb56395dc7
Revises: 6ce864023ee4
Create Date: 2024-11-04 10:09:16.397637

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cccb56395dc7'
down_revision: Union[str, None] = '6ce864023ee4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.add_column(sa.Column('id_egg_group_2', sa.Integer))
        batch_op.create_foreign_key('fk_pokemones_egg_group_2', 'egg_group', ['id_egg_group_2'], ['id_egg'])


def downgrade() -> None:
    with op.batch_alter_table('pokemones') as batch_op:
        batch_op.drop_constraint('fk_pokemones_egg_group_2', type_ = 'foreignkey')
        batch_op.drop_column('id_egg_group_2')
