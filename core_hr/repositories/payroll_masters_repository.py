from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core_hr.models import SalaryStructure, LeaveBalance, LeavePolicy, StatutoryRule

class PayrollMastersRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # SalaryStructure
    async def list_salary_structures(self, tenant_id: int = None):
        q = select(SalaryStructure)
        if tenant_id:
            q = q.where(SalaryStructure.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_salary_structure(self, payload: dict):
        ss = SalaryStructure(**payload)
        self.db.add(ss)
        await self.db.commit()
        await self.db.refresh(ss)
        return ss

    # LeaveBalance
    async def list_leave_balances(self, tenant_id: int = None):
        q = select(LeaveBalance)
        if tenant_id:
            q = q.where(LeaveBalance.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_leave_balance(self, payload: dict):
        lb = LeaveBalance(**payload)
        self.db.add(lb)
        await self.db.commit()
        await self.db.refresh(lb)
        return lb

    # LeavePolicy
    async def list_leave_policies(self, tenant_id: int = None):
        q = select(LeavePolicy)
        if tenant_id:
            q = q.where(LeavePolicy.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_leave_policy(self, payload: dict):
        lp = LeavePolicy(**payload)
        self.db.add(lp)
        await self.db.commit()
        await self.db.refresh(lp)
        return lp

    # StatutoryRule
    async def list_statutory_rules(self, tenant_id: int = None):
        q = select(StatutoryRule)
        if tenant_id:
            q = q.where(StatutoryRule.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_statutory_rule(self, payload: dict):
        sr = StatutoryRule(**payload)
        self.db.add(sr)
        await self.db.commit()
        await self.db.refresh(sr)
        return sr
