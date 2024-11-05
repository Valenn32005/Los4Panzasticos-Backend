"""crear tabla naturalezas

Revision ID: 4b58cb14615b
Revises: 
Create Date: 2024-11-05 00:08:33.278468

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4b58cb14615b'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       "naturalezas",
       sa.Column("id_naturalezas", sa.Integer, primary_key=True),
       sa.Column('nombre', sa.Text, nullable=False),
   )
def downgrade() -> None:
    op.drop_table('naturalezas')

