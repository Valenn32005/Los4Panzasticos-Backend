"""creacion relacion equipo_integrantes equipo

Revision ID: e2f7db426a7d
Revises: 9b3b6be6dd2d
Create Date: 2024-11-05 01:09:57.206212

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e2f7db426a7d'
down_revision: Union[str, None] = '9b3b6be6dd2d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    with op.batch_alter_table('equipo') as batch_op:
        batch_op.add_column(sa.Column('id_equipo', sa.Integer, nullable=False))
        batch_op.create_foreign_key('fk_equipo_integrantes_equipo', 'equipo_integrantes', ['id_equipo'], ['id_equipo'])

def downgrade() -> None:
    with op.batch_alter_table('equipo') as batch_op:
        batch_op.drop_constraint('fk_equipo_integrantes_equipo', type_='foreignkey')
        batch_op.drop_column('id_equipo')
