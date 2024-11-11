"""Llenado de tabla relaciones

Revision ID: 06b4744116f5
Revises: 519e2a1d4385
Create Date: 2024-11-07 16:46:49.477981

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from seeds.seed_relaciones import seed_relaciones_clases

# revision identifiers, used by Alembic.
revision: str = '06b4744116f5'
down_revision: Union[str, None] = '519e2a1d4385'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_relaciones_clases()


def downgrade() -> None:
    op.execute("DELETE FROM relacion_tipo")
