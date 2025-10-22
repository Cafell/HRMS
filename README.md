HRMS Backend Scaffold - Updated
==============================
Includes:
- Leave accrual & carry-forward policies (config-driven per tenant)
- Configurable statutory rules table (tenant/country level) and Alembic scaffolding
- Notification workflows (email via SMTP or logged) for leave approvals and attendance corrections
- Attendance masters: shifts, holidays, employee_shift_assignments, exceptions, corrections

How to run migrations (example):
1. Configure DATABASE_URL in .env
2. Install requirements
3. Run: alembic upgrade head  (ensure alembic.ini is configured or use -x to set url)

Notes:
- SMTP settings: configure SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS in .env to enable sending emails.
- The Alembic env.py reads DB URL from common.config settings (from .env) when running migrations programmatically.
