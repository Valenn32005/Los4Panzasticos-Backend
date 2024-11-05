"""Creacion tabla estadisticas

Revision ID: b0df3d88046b
Revises: 16418657fd2f
Create Date: 2024-11-03 22:37:36.576608

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b0df3d88046b'
down_revision: Union[str, None] = '16418657fd2f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'estadisticas',
        sa.Column('id_stats', sa.Integer, primary_key=True, autoincrement=True, nullable=False),
        sa.Column('hp', sa.Integer, nullable=False),
        sa.Column('attack', sa.Integer, nullable=False),
        sa.Column('defense', sa.Integer, nullable=False),
        sa.Column('special-attack', sa.Integer, nullable=False),
        sa.Column('special-defense', sa.Integer, nullable=False),
        sa.Column('speed', sa.Integer, nullable=False),
    )


def downgrade() -> None:
    op.drop_table('estadisticas')
