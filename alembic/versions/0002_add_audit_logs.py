"""add audit_logs table

Revision ID: 0002_add_audit_logs
Revises: 0001_initial
Create Date: 2025-10-21 00:00:00.000001
"""
from alembic import op
import sqlalchemy as sa

revision = '0002_add_audit_logs'
down_revision = '0001_initial'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('audit_logs',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('tenant_id', sa.Integer(), nullable=False),
        sa.Column('module_name', sa.String(length=50), nullable=False),
        sa.Column('action_type', sa.String(length=50), nullable=False),
        sa.Column('reference_id', sa.Integer(), nullable=True),
        sa.Column('performed_by', sa.Integer(), nullable=True),
        sa.Column('performed_at', sa.DateTime(), server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('old_value', sa.String(length=2000), nullable=True),
        sa.Column('new_value', sa.String(length=2000), nullable=True),
        sa.Column('remarks', sa.Text(), nullable=True),
        sa.Column('ip_address', sa.String(length=45), nullable=True),
        sa.Column('user_agent', sa.Text(), nullable=True)
    )
    op.create_index('ix_audit_tenant_performed', 'audit_logs', ['tenant_id', 'performed_at'])

def downgrade():
    op.drop_index('ix_audit_tenant_performed', table_name='audit_logs')
    op.drop_table('audit_logs')
