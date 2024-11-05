"""creacion tabla equipo

Revision ID: 5eec535f148b
Revises: e5dac52883c4
Create Date: 2024-11-05 00:12:49.611405

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5eec535f148b'
down_revision: Union[str, None] = 'e5dac52883c4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
   op.create_table(
       "equipo",
       sa.Column('nombre', sa.Text, nullable=False),
       sa.Column('generacion', sa.Integer, nullable=True),
       sa.Column('id_pokemones', sa.Integer, nullable=True),
       sa.Column('id_naturaleza', sa.Integer, nullable=True),
   )
def downgrade() -> None:
    op.drop_table('equipo')