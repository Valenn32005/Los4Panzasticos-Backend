"""Crear relacion 1 1 entre clases y relacion_tipo

Revision ID: 6ce864023ee4
Revises: 0e0c75f4c123
Create Date: 2024-11-03 22:57:50.462525

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6ce864023ee4'
down_revision: Union[str, None] = '0e0c75f4c123'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('relacion_tipo') as batch_op:
        batch_op.create_foreign_key('fk_relacion_id_clase', 'clases', ['id_clase_a_comparar'], ['id_clase'])


def downgrade() -> None:
    with op.batch_alter_table('relacion_tipo') as batch_op:
        batch_op.drop_constraint('fk_relacion_id_clase', type_= 'foreignkey')
