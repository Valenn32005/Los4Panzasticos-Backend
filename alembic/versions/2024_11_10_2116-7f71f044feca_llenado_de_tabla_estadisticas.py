"""Llenado de tabla estadisticas

Revision ID: 7f71f044feca
Revises: 06b4744116f5
Create Date: 2024-11-10 21:16:34.895063

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from seeds.seed_stats import seed_stats

# revision identifiers, used by Alembic.
revision: str = '7f71f044feca'
down_revision: Union[str, None] = '06b4744116f5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_stats()

def downgrade() -> None:
    op.execute("DELETE FROM estadisticas")

