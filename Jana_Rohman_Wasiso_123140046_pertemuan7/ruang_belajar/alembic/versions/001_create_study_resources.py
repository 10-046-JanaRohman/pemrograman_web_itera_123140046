"""Create related study category and resource tables."""

from alembic import op
import sqlalchemy as sa


revision = "p7_001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "p7_categories",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(100), nullable=False, unique=True),
        sa.Column("description", sa.Text()),
    )
    op.create_table(
        "p7_resources",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(150), nullable=False),
        sa.Column("url", sa.Text(), nullable=False),
        sa.Column("notes", sa.Text()),
        sa.Column("category_id", sa.Integer(), sa.ForeignKey("p7_categories.id", ondelete="RESTRICT"), nullable=False),
        sa.UniqueConstraint("title", "category_id"),
    )


def downgrade():
    op.drop_table("p7_resources")
    op.drop_table("p7_categories")

