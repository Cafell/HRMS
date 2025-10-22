from sqlalchemy.ext.asyncio import AsyncSession
from core_hr.models import Employee, Department, Designation, Tenant
from sqlalchemy import select
from sqlalchemy.exc import NoResultFound

class CoreHRRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # Employees
    async def get_employee(self, emp_id: int):
        q = await self.db.execute(select(Employee).where(Employee.emp_id==emp_id))
        emp = q.scalars().first()
        if not emp:
            raise NoResultFound("Employee not found")
        return emp

    async def list_employees(self, tenant_id: int):
        q = await self.db.execute(select(Employee).where(Employee.tenant_id==tenant_id))
        return q.scalars().all()

    async def create_employee(self, payload: dict):
        emp = Employee(**payload)
        self.db.add(emp)
        await self.db.commit()
        await self.db.refresh(emp)
        return emp

    # Departments
    async def list_departments(self, tenant_id: int):
        q = await self.db.execute(select(Department).where(Department.tenant_id==tenant_id))
        return q.scalars().all()
