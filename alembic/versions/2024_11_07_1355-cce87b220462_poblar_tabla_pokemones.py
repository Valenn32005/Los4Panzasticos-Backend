"""Poblar tabla pokemones

Revision ID: cce87b220462
Revises: ed7b82478d87
Create Date: 2024-11-07 13:55:59.666696

"""
from typing import Sequence, Union
from seeds.seed_pokemons import seed_pokemones
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cce87b220462'
down_revision: Union[str, None] = 'ed7b82478d87'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    seed_pokemones()


def downgrade() -> None:
    op.execute("DELETE FROM pokemones")
