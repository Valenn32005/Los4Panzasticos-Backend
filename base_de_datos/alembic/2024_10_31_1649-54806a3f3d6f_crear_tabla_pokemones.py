"""Crear tabla pokemones

Revision ID: 54806a3f3d6f
Revises: 
Create Date: 2024-10-31 16:49:30.476552

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '54806a3f3d6f'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'pokemones',
        sa.Column('id_pokemon', sa.Integer, primary_key=True, autoincrement=True, nullable=False),
        sa.Column('nombre', sa.Text, nullable=False),
        sa.Column('altura', sa.Integer, nullable=False),
        sa.Column('peso', sa.Integer, nullable=False),
        sa.Column('imagen', sa.Text)
    )


def downgrade() -> None:
    op.drop_table ('pokemones')
    
