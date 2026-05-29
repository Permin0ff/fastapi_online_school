"""course lifecycle status

Revision ID: d7d2aaf1a896
Revises: a156638bab87
Create Date: 2026-05-29 10:01:04.880310

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd7d2aaf1a896'
down_revision: Union[str, Sequence[str], None] = 'a156638bab87'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


from alembic import op
import sqlalchemy as sa


def upgrade() -> None:
    op.add_column(
        'courses',
        sa.Column(
            'status',
            sa.String(length=32),
            nullable=False,
            server_default='published',
        ),
    )
    op.create_index('ix_courses_status', 'courses', ['status'], unique=False)


def downgrade() -> None:
    op.drop_index('ix_courses_status', table_name='courses')
    op.drop_column('courses', 'status')
