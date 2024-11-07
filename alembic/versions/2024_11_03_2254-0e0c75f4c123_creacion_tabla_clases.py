"""Creacion tabla clases

Revision ID: 0e0c75f4c123
Revises: 776f99069d7d
Create Date: 2024-11-03 22:54:53.107096

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0e0c75f4c123'
down_revision: Union[str, None] = '776f99069d7d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'clases',
        sa.Column('id_clase', sa.Integer, primary_key=True, autoincrement=False, nullable=False),
        sa.Column('nombre', sa.Text, nullable=False)
    )


def downgrade() -> None:
    op.drop_table('clases')
