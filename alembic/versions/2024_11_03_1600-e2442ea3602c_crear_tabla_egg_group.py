"""Crear tabla egg_group

Revision ID: e2442ea3602c
Revises: 54806a3f3d6f
Create Date: 2024-11-03 16:00:09.353449

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e2442ea3602c'
down_revision: Union[str, None] = '54806a3f3d6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'egg_group',
        sa.Column('id_egg', sa.Integer, primary_key=True,autoincrement=False, nullable=False),
        sa.Column('nombre', sa.Text, nullable=False)
    )


def downgrade() -> None:
    op.drop_table ('egg_group')

