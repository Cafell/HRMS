from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from core_hr.services.masters_service import MastersService
from common.db import get_db
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

# Payloads
class TenantPayload(BaseModel):
    tenant_name: str

class DepartmentPayload(BaseModel):
    tenant_id: int
    dept_name: str

class DesignationPayload(BaseModel):
    tenant_id: int
    designation_name: str

# Tenant Endpoints
@router.get("/tenants")
async def list_tenants(db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.list_tenants()

@router.post("/tenants")
async def create_tenant(payload: TenantPayload, db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.create_tenant(payload.dict())

# Department Endpoints
@router.get("/departments")
async def list_departments(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.list_departments(tenant_id)

@router.post("/departments")
async def create_department(payload: DepartmentPayload, db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.create_department(payload.dict())

# Designation Endpoints
@router.get("/designations")
async def list_designations(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.list_designations(tenant_id)

@router.post("/designations")
async def create_designation(payload: DesignationPayload, db: AsyncSession = Depends(get_db)):
    service = MastersService(db)
    return await service.create_designation(payload.dict())
