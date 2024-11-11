"""Poblar tabla habilidades

Revision ID: 1d506c9d8470
Revises: cce87b220462
Create Date: 2024-11-07 15:31:24.950684

"""
from typing import Sequence, Union
from seeds.seed_abilities import seed_habilidades
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1d506c9d8470'
down_revision: Union[str, None] = 'cce87b220462'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_habilidades()


def downgrade() -> None:
    op.execute("DELETE FROM habilidades")
