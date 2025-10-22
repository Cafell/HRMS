from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import NoResultFound
from core_hr.models import Tenant, Department, Designation

class MastersRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # Tenant
    async def list_tenants(self):
        q = await self.db.execute(select(Tenant))
        return q.scalars().all()

    async def create_tenant(self, payload: dict):
        tenant = Tenant(**payload)
        self.db.add(tenant)
        await self.db.commit()
        await self.db.refresh(tenant)
        return tenant

    # Department
    async def list_departments(self, tenant_id: int = None):
        q = select(Department)
        if tenant_id:
            q = q.where(Department.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_department(self, payload: dict):
        dept = Department(**payload)
        self.db.add(dept)
        await self.db.commit()
        await self.db.refresh(dept)
        return dept

    # Designation
    async def list_designations(self, tenant_id: int = None):
        q = select(Designation)
        if tenant_id:
            q = q.where(Designation.tenant_id == tenant_id)
        result = await self.db.execute(q)
        return result.scalars().all()

    async def create_designation(self, payload: dict):
        desig = Designation(**payload)
        self.db.add(desig)
        await self.db.commit()
        await self.db.refresh(desig)
        return desig
