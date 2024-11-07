"""TABLA movimientos

Revision ID: 169736fafcb5
Revises: cd00a9006bc5
Create Date: 2024-11-05 01:26:59.217090

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '169736fafcb5'
down_revision: Union[str, None] = 'cd00a9006bc5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       'movimientos',
       sa.Column('id_movimiento', sa.Integer,primary_key=True, autoincrement=False),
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


