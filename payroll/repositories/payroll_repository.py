from sqlalchemy.ext.asyncio import AsyncSession
from payroll.models import PayrollRun, PayrollDetail
from sqlalchemy import select, text

class PayrollRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_run(self, payload: dict):
        pr = PayrollRun(**payload)
        self.db.add(pr)
        await self.db.commit()
        await self.db.refresh(pr)
        return pr

    async def create_detail(self, payload: dict):
        pd = PayrollDetail(**payload)
        self.db.add(pd)
        await self.db.commit()
        await self.db.refresh(pd)
        return pd

    async def list_details_for_run(self, run_id: int):
        q = await self.db.execute(select(PayrollDetail).where(PayrollDetail.run_id==run_id))
        return q.scalars().all()

    async def get_statutory_rule(self, tenant_id:int, country:str=None):
        # Try tenant-specific rule first, then country-level default
        if tenant_id:
            q = await self.db.execute(text("SELECT * FROM statutory_rules WHERE tenant_id=:tid LIMIT 1""), {'tid': tenant_id})
            r = q.mappings().first()
            if r:
                return r
        if country:
            q2 = await self.db.execute(text("SELECT * FROM statutory_rules WHERE country=:country LIMIT 1""), {'country': country})
            return q2.mappings().first()
        return None
