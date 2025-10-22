from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from leave.services.leave_service import LeaveService
from leave.repositories.leave_repository import LeaveRepository
from common.db import get_db
from pydantic import BaseModel
from typing import Optional, List
from datetime import date

router = APIRouter()

# Pydantic schemas
class LeaveApplyPayload(BaseModel):
    tenant_id: int
    emp_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    total_days: Optional[float] = None
    reason: Optional[str] = None

class LeaveApprovePayload(BaseModel):
    leave_request_id: int
    approver_id: int
    approve: bool

# Controller endpoints
@router.post("/apply")
async def apply_leave(payload: LeaveApplyPayload, db: AsyncSession = Depends(get_db)):
    service = LeaveService(db)
    try:
        return await service.apply_leave(payload.dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/employee/{tenant_id}/{emp_id}")
async def list_leaves(tenant_id: int, emp_id: int, db: AsyncSession = Depends(get_db)):
    service = LeaveService(db)
    return await service.list_by_emp(tenant_id, emp_id)

@router.post("/approve")
async def approve_leave(payload: LeaveApprovePayload, db: AsyncSession = Depends(get_db)):
    service = LeaveService(db)
    try:
        return await service.approve_leave(payload.leave_request_id, payload.approver_id, payload.approve)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/accrue-monthly/{tenant_id}")
async def accrue_monthly(tenant_id: int, db: AsyncSession = Depends(get_db)):
    service = LeaveService(db)
    return await service.accrue_monthly_leaves(tenant_id)

@router.post("/carry-forward/{tenant_id}/{year}")
async def carry_forward(tenant_id: int, year: int, db: AsyncSession = Depends(get_db)):
    service = LeaveService(db)
    return await service.carry_forward_year_end(tenant_id, year)
