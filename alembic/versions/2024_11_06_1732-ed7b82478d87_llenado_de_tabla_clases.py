"""Llenado de tabla clases

Revision ID: ed7b82478d87
Revises: 9c8d614f8f6b
Create Date: 2024-11-06 17:32:47.166750

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from seeds.seed_clases import seed_clases

# revision identifiers, used by Alembic.
revision: str = 'ed7b82478d87'
down_revision: Union[str, None] = '9c8d614f8f6b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_clases()


def downgrade() -> None:
    op.execute("DELETE FROM clases")
