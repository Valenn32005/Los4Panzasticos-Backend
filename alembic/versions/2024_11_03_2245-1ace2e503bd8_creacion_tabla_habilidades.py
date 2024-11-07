"""Creacion tabla habilidades

Revision ID: 1ace2e503bd8
Revises: b0df3d88046b
Create Date: 2024-11-03 22:45:28.167442

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1ace2e503bd8'
down_revision: Union[str, None] = 'b0df3d88046b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'habilidades',
        sa.Column('id_habilidad', sa.Integer, primary_key=True,autoincrement=False, nullable=False),
        sa.Column('nombre', sa.Text, nullable=False)
    )


def downgrade() -> None:
    op.drop_table('habilidades')
