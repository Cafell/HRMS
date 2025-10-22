from leave.repositories.leave_repository import LeaveRepository
from datetime import date, timedelta
from sqlalchemy.exc import NoResultFound
from common.notifications import send_email
from common.logger import log_audit
from sqlalchemy.ext.asyncio import AsyncSession
from core_hr.models import LeaveBalance, LeavePolicy
import asyncio

class LeaveService:
    def __init__(self, db: AsyncSession):
        self.repo = LeaveRepository(db)
        self.db = db

    async def apply_leave(self, payload):
        if payload.get('start_date') > payload.get('end_date'):
            raise ValueError('start_date must be <= end_date')
        payload.setdefault('status', 'Pending')
        return await self.repo.apply_leave(payload)

    async def list_by_emp(self, tenant_id, emp_id):
        return await self.repo.list_by_emp(tenant_id, emp_id)

    async def approve_leave(self, leave_request_id:int, approver_id:int, approve:bool):
        status = 'Approved' if approve else 'Rejected'
        lr = await self.repo.approve_leave(leave_request_id, status)
        if status == 'Approved':
            days = float(lr.total_days or 0)
            await self.repo.deduct_leave_balance(lr.tenant_id, lr.emp_id, lr.leave_type_id, days)
            # notify employee
            async with self.db as session:
                res = await session.execute("SELECT email FROM employees WHERE emp_id=:emp_id", {'emp_id': lr.emp_id})
                row = res.mappings().first()
                email = row.get('email') if row else None
            subject = f"Your leave request #{lr.leave_request_id} has been {status}"
            body = f"Hello,\n\nYour leave request from {lr.start_date} to {lr.end_date} for {days} days is {status}.\n\nRegards,"
            if email:
                asyncio.create_task(send_email(email, subject, body, tenant_id=lr.tenant_id))
        else:
            async with self.db as session:
                res = await session.execute("SELECT email FROM employees WHERE emp_id=:emp_id", {'emp_id': lr.emp_id})
                row = res.mappings().first()
                email = row.get('email') if row else None
            subject = f"Your leave request #{lr.leave_request_id} was Rejected"
            body = f"Hello,\n\nYour leave request from {lr.start_date} to {lr.end_date} was rejected.\n\nRegards,"
            if email:
                asyncio.create_task(send_email(email, subject, body, tenant_id=lr.tenant_id))
        return lr

    async def accrue_monthly_leaves(self, tenant_id:int):
        # Fetch policies for tenant and apply accrual to balances monthly
        async with self.db as session:
            res = await session.execute("SELECT policy_id, leave_type_id, accrual_per_month, max_balance, carry_forward_limit FROM leave_policy WHERE tenant_id=:tenant_id", {'tenant_id': tenant_id})
            policies = res.mappings().all()
            # fetch employees
            emp_rows = await session.execute("SELECT employee_id FROM salary_structure WHERE tenant_id=:tenant_id", {'tenant_id': tenant_id})
            emps = emp_rows.mappings().all()
            for p in policies:
                lt_id = p['leave_type_id']
                accr = float(p['accrual_per_month'] or 0)
                max_bal = float(p['max_balance'] or 99999)
                for e in emps:
                    emp_id = e['employee_id']
                    # get or create balance
                    lb = await session.execute("SELECT balance_id, balance FROM leave_balance WHERE tenant_id=:tenant_id AND emp_id=:emp_id AND leave_type_id=:lt", {'tenant_id': tenant_id, 'emp_id': emp_id, 'lt': lt_id})
                    lbrow = lb.mappings().first()
                    if not lbrow:
                        await session.execute("INSERT INTO leave_balance (tenant_id, emp_id, leave_type_id, balance) VALUES (:tenant_id, :emp_id, :lt, :bal)", {'tenant_id': tenant_id, 'emp_id': emp_id, 'lt': lt_id, 'bal': accr})
                        await session.commit()
                    else:
                        new_bal = float(lbrow['balance']) + accr
                        if new_bal > max_bal:
                            new_bal = max_bal
                        await session.execute("UPDATE leave_balance SET balance=:nb WHERE balance_id=:bid", {'nb': new_bal, 'bid': lbrow['balance_id']})
                        await session.commit()
            return True

    async def carry_forward_year_end(self, tenant_id:int, year:int):
        # At year end, carry forward balances according to policy
        async with self.db as session:
            policies = await session.execute("SELECT policy_id, leave_type_id, carry_forward_limit FROM leave_policy WHERE tenant_id=:tenant_id", {'tenant_id': tenant_id})
            policies = policies.mappings().all()
            for p in policies:
                lt = p['leave_type_id']
                limit = float(p['carry_forward_limit'] or 0)
                lbs = await session.execute("SELECT balance_id, emp_id, balance FROM leave_balance WHERE tenant_id=:tenant_id AND leave_type_id=:lt", {'tenant_id': tenant_id, 'lt': lt})
                for lb in lbs.mappings().all():
                    bal = float(lb['balance'])
                    carry = bal if bal<=limit else limit
                    # set new balance to carry (or apply company rules e.g., reset to carry)
                    await session.execute("UPDATE leave_balance SET balance=:carry WHERE balance_id=:bid", {'carry': carry, 'bid': lb['balance_id']})
                    await session.commit()
            return True
