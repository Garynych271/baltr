"""make created_at timezone aware

Revision ID: 53bdc8266504
Revises: c4a1b2d3e5f6
Create Date: 2025-12-09 18:01:24.497006

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '53bdc8266504'
down_revision: Union[str, Sequence[str], None] = 'c4a1b2d3e5f6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # deadlines
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN due_date TYPE timestamptz
        USING due_date AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN created_at TYPE timestamptz
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN updated_at TYPE timestamptz
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # habits
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN last_done_at TYPE timestamptz
        USING last_done_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN created_at TYPE timestamptz
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN updated_at TYPE timestamptz
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # messages
    op.execute("""
        ALTER TABLE messages
        ALTER COLUMN created_at TYPE timestamptz
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # tasks
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN due_date TYPE timestamptz
        USING due_date AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN created_at TYPE timestamptz
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN updated_at TYPE timestamptz
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # user_context
    op.execute("""
        ALTER TABLE user_context
        ALTER COLUMN last_active_at TYPE timestamptz
        USING last_active_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # users
    op.execute("""
        ALTER TABLE users
        ALTER COLUMN created_at TYPE timestamptz
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE users
        ALTER COLUMN updated_at TYPE timestamptz
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # индекс как в автогенe
    op.create_index(op.f("ix_tasks_user_id"), "tasks", ["user_id"], unique=False)
    op.create_index(op.f("ix_messages_user_id"), "messages", ["user_id"], unique=False)
    op.create_index(op.f("ix_deadlines_user_id"), "deadlines", ["user_id"], unique=False)


    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN due_date TYPE timestamp without time zone
        USING due_date AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN created_at TYPE timestamp without time zone
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE deadlines
        ALTER COLUMN updated_at TYPE timestamp without time zone
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # habits
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN last_done_at TYPE timestamp without time zone
        USING last_done_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN created_at TYPE timestamp without time zone
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE habits
        ALTER COLUMN updated_at TYPE timestamp without time zone
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # messages
    op.execute("""
        ALTER TABLE messages
        ALTER COLUMN created_at TYPE timestamp without time zone
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # tasks
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN due_date TYPE timestamp without time zone
        USING due_date AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN created_at TYPE timestamp without time zone
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE tasks
        ALTER COLUMN updated_at TYPE timestamp without time zone
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # user_context
    op.execute("""
        ALTER TABLE user_context
        ALTER COLUMN last_active_at TYPE timestamp without time zone
        USING last_active_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    # users
    op.execute("""
        ALTER TABLE users
        ALTER COLUMN created_at TYPE timestamp without time zone
        USING created_at AT TIME ZONE 'Asia/Qyzylorda';
    """)
    op.execute("""
        ALTER TABLE users
        ALTER COLUMN updated_at TYPE timestamp without time zone
        USING updated_at AT TIME ZONE 'Asia/Qyzylorda';
    """)

    op.drop_index(op.f("ix_tasks_user_id"), table_name = "tasks")
    op.drop_index(op.f("ix_messages_user_id"), table_name = "messages")
    op.drop_index(op.f("ix_deadlines_user_id"), table_name = "deadlines")


    # ### end Alembic commands ###
