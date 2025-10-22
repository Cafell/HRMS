from core_hr.repositories.payroll_masters_repository import PayrollMastersRepository

class PayrollMastersService:
    def __init__(self, db):
        self.repo = PayrollMastersRepository(db)

    # SalaryStructure
    async def list_salary_structures(self, tenant_id: int = None):
        return await self.repo.list_salary_structures(tenant_id)

    async def create_salary_structure(self, payload: dict):
        return await self.repo.create_salary_structure(payload)

    # LeaveBalance
    async def list_leave_balances(self, tenant_id: int = None):
        return await self.repo.list_leave_balances(tenant_id)

    async def create_leave_balance(self, payload: dict):
        return await self.repo.create_leave_balance(payload)

    # LeavePolicy
    async def list_leave_policies(self, tenant_id: int = None):
        return await self.repo.list_leave_policies(tenant_id)

    async def create_leave_policy(self, payload: dict):
        return await self.repo.create_leave_policy(payload)

    # StatutoryRule
    async def list_statutory_rules(self, tenant_id: int = None):
        return await self.repo.list_statutory_rules(tenant_id)

    async def create_statutory_rule(self, payload: dict):
        return await self.repo.create_statutory_rule(payload)
