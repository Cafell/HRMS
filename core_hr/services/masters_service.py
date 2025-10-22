from core_hr.repositories.masters_repository import MastersRepository

class MastersService:
    def __init__(self, db):
        self.repo = MastersRepository(db)

    # Tenant
    async def list_tenants(self):
        return await self.repo.list_tenants()

    async def create_tenant(self, payload: dict):
        return await self.repo.create_tenant(payload)

    # Department
    async def list_departments(self, tenant_id: int = None):
        return await self.repo.list_departments(tenant_id)

    async def create_department(self, payload: dict):
        return await self.repo.create_department(payload)

    # Designation
    async def list_designations(self, tenant_id: int = None):
        return await self.repo.list_designations(tenant_id)

    async def create_designation(self, payload: dict):
        return await self.repo.create_designation(payload)
