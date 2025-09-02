"""add phone number column to post table

Revision ID: 68a0a1c4691e
Revises: 1c524a470b5f
Create Date: 2025-08-31 21:42:10.678143

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '68a0a1c4691e'
down_revision: Union[str, Sequence[str], None] = '1c524a470b5f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('phone_number', sa.String, nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'phone_number')
    pass
