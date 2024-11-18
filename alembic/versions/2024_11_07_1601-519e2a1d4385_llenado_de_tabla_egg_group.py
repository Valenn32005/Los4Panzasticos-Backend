"""Llenado de tabla egg_group

Revision ID: 519e2a1d4385
Revises: 1d506c9d8470
Create Date: 2024-11-07 16:01:59.342498

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from seeds.seed_egg_group import seed_egg_group

# revision identifiers, used by Alembic.
revision: str = '519e2a1d4385'
down_revision: Union[str, None] = '1d506c9d8470'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_egg_group()


def downgrade() -> None:
    op.execute("DELETE FROM egg_group")
