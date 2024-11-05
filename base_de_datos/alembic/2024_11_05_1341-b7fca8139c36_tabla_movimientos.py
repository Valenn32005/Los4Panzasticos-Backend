"""TABLA movimientos

Revision ID: b7fca8139c36
Revises: d93133f3dc1e
Create Date: 2024-11-05 13:41:29.563275

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b7fca8139c36'
down_revision: Union[str, None] = 'd93133f3dc1e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   op.create_table(
       'movimientos',
       sa.Column('id_movimiento', sa.Integer,autoincrement=True,primary_key=True),
       sa.Column('nombre', sa.Text, nullable=False),
       sa.Column('tipo', sa.Text, nullable=False),
       sa.Column('potencia', sa.Integer),
       sa.Column('precision', sa.Integer),
       sa.Column('usos', sa.Integer),
       sa.Column('generacion', sa.Text, nullable=False),
       sa.Column('categoria', sa.Text, nullable=False),
       sa.Column('effect', sa.Text, nullable=False),
   )     
    
def downgrade() -> None:
    op.drop_table('movimientos')
    