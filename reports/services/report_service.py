from reports.repositories.report_repository import ReportRepository

class ReportService:
    def __init__(self, db):
        self.repo = ReportRepository(db)

    async def audit_logs(self, tenant_id, limit=100, offset=0):
        return await self.repo.get_audit_logs(tenant_id, limit, offset)
