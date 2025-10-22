"""initial migration

Revision ID: 0001_initial
Revises: 
Create Date: 2025-10-21 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Note: This initial migration creates only new tables added for policies/statutory/notifications.
    op.create_table('leave_policy',
        sa.Column('policy_id', sa.Integer(), primary_key=True),
        sa.Column('tenant_id', sa.Integer(), nullable=False),
        sa.Column('leave_type_id', sa.Integer(), nullable=False),
        sa.Column('accrual_per_month', sa.Numeric(6,2), nullable=True),
        sa.Column('max_balance', sa.Numeric(8,2), nullable=True),
        sa.Column('carry_forward_limit', sa.Numeric(8,2), nullable=True),
        sa.Column('probation_months', sa.Integer(), nullable=True),
        sa.Column('effective_from', sa.Date(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'))
    )
    op.create_table('statutory_rules',
        sa.Column('rule_id', sa.Integer(), primary_key=True),
        sa.Column('tenant_id', sa.Integer(), nullable=True),
        sa.Column('country', sa.String(length=50), nullable=False),
        sa.Column('pf_employee_percent', sa.Numeric(5,2), nullable=True),
        sa.Column('pf_employer_percent', sa.Numeric(5,2), nullable=True),
        sa.Column('esi_employee_percent', sa.Numeric(5,2), nullable=True),
        sa.Column('esi_employer_percent', sa.Numeric(5,2), nullable=True),
        sa.Column('tds_threshold', sa.Numeric(12,2), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP'))
    )
    op.create_table('notification_logs',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('tenant_id', sa.Integer(), nullable=True),
        sa.Column('to_address', sa.String(length=200), nullable=True),
        sa.Column('subject', sa.String(length=300), nullable=True),
        sa.Column('body', sa.Text(), nullable=True),
        sa.Column('medium', sa.String(length=50), nullable=True),
        sa.Column('status', sa.String(length=50), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('processed_at', sa.DateTime(), nullable=True)
    )

def downgrade():
    op.drop_table('notification_logs')
    op.drop_table('statutory_rules')
    op.drop_table('leave_policy')
