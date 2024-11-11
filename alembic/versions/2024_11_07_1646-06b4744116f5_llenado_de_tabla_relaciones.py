"""Llenado de tabla relaciones

Revision ID: 06b4744116f5
Revises: 18279c1d48d9
Create Date: 2024-11-07 16:46:49.477981

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from seeds.seed_relaciones import seed_relaciones_clases

# revision identifiers, used by Alembic.
revision: str = '06b4744116f5'
down_revision: Union[str, None] = '18279c1d48d9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_relaciones_clases()


def downgrade() -> None:
    op.execute("DELETE FROM relacion_tipo")
