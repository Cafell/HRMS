from core_hr.repositories.core_hr_repository import CoreHRRepository

class CoreHRService:
    def __init__(self, db):
        self.repo = CoreHRRepository(db)
        self.db = db

    async def get_employee(self, emp_id: int):
        return await self.repo.get_employee(emp_id)

    async def list_employees(self, tenant_id: int):
        return await self.repo.list_employees(tenant_id)

    async def create_employee(self, payload: dict):
        return await self.repo.create_employee(payload)

    async def list_departments(self, tenant_id: int):
        return await self.repo.list_departments(tenant_id)
