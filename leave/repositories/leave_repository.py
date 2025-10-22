from sqlalchemy.ext.asyncio import AsyncSession
from leave.models import LeaveRequest, LeaveType
from core_hr.models import LeaveBalance, LeavePolicy
from sqlalchemy import text, select, update
from sqlalchemy.exc import NoResultFound

class LeaveRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def apply_leave(self, payload: dict):
        lr = LeaveRequest(**payload)
        self.db.add(lr)
        await self.db.commit()
        await self.db.refresh(lr)
        return lr

    async def list_by_emp(self, tenant_id: int, emp_id: int):
        q = await self.db.execute("SELECT * FROM leave_requests WHERE tenant_id=:tenant_id AND emp_id=:emp_id ORDER BY applied_on DESC", {'tenant_id': tenant_id, 'emp_id': emp_id})
        return [dict(r) for r in q.mappings().all()]

    async def get_leave_type(self, tenant_id:int, leave_type_id:int):
        q = await self.db.execute(select(LeaveType).where(LeaveType.leave_type_id==leave_type_id, LeaveType.tenant_id==tenant_id))
        lt = q.scalars().first()
        if not lt:
            raise NoResultFound('Leave type not found')
        return lt

    async def approve_leave(self, leave_request_id:int, status:str):
        q = await self.db.execute(select(LeaveRequest).where(LeaveRequest.leave_request_id==leave_request_id))
        lr = q.scalars().first()
        if not lr:
            raise NoResultFound('Leave request not found')
        lr.status = status
        self.db.add(lr)
        await self.db.commit()
        await self.db.refresh(lr)
        return lr

    async def get_leave_balance(self, tenant_id:int, emp_id:int, leave_type_id:int):
        q = await self.db.execute(select(LeaveBalance).where(LeaveBalance.tenant_id==tenant_id, LeaveBalance.emp_id==emp_id, LeaveBalance.leave_type_id==leave_type_id))
        lb = q.scalars().first()
        return lb

    async def deduct_leave_balance(self, tenant_id:int, emp_id:int, leave_type_id:int, days:float):
        lb = await self.get_leave_balance(tenant_id, emp_id, leave_type_id)
        if not lb:
            lb = LeaveBalance(tenant_id=tenant_id, emp_id=emp_id, leave_type_id=leave_type_id, balance=0)
            self.db.add(lb)
            await self.db.commit()
            await self.db.refresh(lb)
        if float(lb.balance) < days:
            raise ValueError('Insufficient leave balance')
        lb.balance = float(lb.balance) - days
        self.db.add(lb)
        await self.db.commit()
        await self.db.refresh(lb)
        return lb

    async def get_policy(self, tenant_id:int, leave_type_id:int):
        q = await self.db.execute(select(LeavePolicy).where(LeavePolicy.tenant_id==tenant_id, LeavePolicy.leave_type_id==leave_type_id))
        return q.scalars().first()
