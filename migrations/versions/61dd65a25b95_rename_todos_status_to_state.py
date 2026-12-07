"""rename todos status to state

Revision ID: 61dd65a25b95
Revises: d4f9c5668fd9
Create Date: 2026-12-07 17:06:07.869717

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '61dd65a25b95'
down_revision: Union[str, Sequence[str], None] = 'd4f9c5668fd9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column('todos', 'status', new_column_name='state')
    op.execute('ALTER TYPE todostatus RENAME TO todostate')


def downgrade() -> None:
    op.execute('ALTER TYPE todostate RENAME TO todostatus')
    op.alter_column('todos', 'state', new_column_name='status')
