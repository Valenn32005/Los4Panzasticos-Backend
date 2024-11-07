"""Creacion tabla relacion_tipo

Revision ID: 776f99069d7d
Revises: 1ace2e503bd8
Create Date: 2024-11-03 22:51:28.462563

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '776f99069d7d'
down_revision: Union[str, None] = '1ace2e503bd8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'relacion_tipo',
        sa.Column('id_relacion', sa.Integer, primary_key=True,autoincrement=False, nullable=False),
        sa.Column('id_clase_a_comparar', sa.Integer, primary_key=True,autoincrement=False, nullable=False),
        sa.Column('damage_factor', sa.Integer, nullable=False)
    )


def downgrade() -> None:
    op.drop_table('relacion_tipo')
