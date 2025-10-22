from fastapi import APIRouter, Depends, Request, HTTPException
from common.db import get_db
from reports.services.report_service import ReportService
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix='/reports', tags=['Reports'])

def get_service(db: AsyncSession = Depends(get_db)):
    return ReportService(db)

@router.get('/audit-logs')
async def audit_logs(request: Request, limit: int = 100, offset: int = 0, service: ReportService = Depends(get_service)):
    tenant_id = request.state.tenant_id
    if not tenant_id:
        raise HTTPException(status_code=400, detail='Tenant header (X-Tenant-Id) required')
    data = await service.audit_logs(tenant_id, limit, offset)
    return {'success': True, 'data': data}
