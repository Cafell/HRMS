from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

class ReportRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_audit_logs(self, tenant_id:int, limit:int=100, offset:int=0):
        q = text("""SELECT id, module_name, action_type, reference_id, performed_by, performed_at, remarks FROM audit_logs WHERE tenant_id=:tenant_id ORDER BY performed_at DESC LIMIT :limit OFFSET :offset""")
        res = await self.db.execute(q, {'tenant_id': tenant_id, 'limit': limit, 'offset': offset})
        return [dict(r) for r in res.mappings().all()]
