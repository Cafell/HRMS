from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from attendance.services.attendance_service import AttendanceService
from common.db import get_db
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class AttendancePayload(BaseModel):
    tenant_id: int
    emp_id: int
    attendance_date: str
    check_in: Optional[str] = None
    check_out: Optional[str] = None
    status: Optional[str] = None

class CorrectionPayload(BaseModel):
    tenant_id: int
    emp_id: int
    attendance_date: str
    reason: str

class ApproveCorrectionPayload(BaseModel):
    correction_id: int
    approver_email: str
    approved: bool


@router.post("/mark")
async def mark_attendance(payload: AttendancePayload, db: AsyncSession = Depends(get_db)):
    service = AttendanceService(db)
    try:
        return await service.mark_attendance(payload.dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/correction/request")
async def request_correction(payload: CorrectionPayload, db: AsyncSession = Depends(get_db)):
    service = AttendanceService(db)
    try:
        return await service.request_correction(payload.dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/correction/list")
async def list_corrections(tenant_id: int, emp_id: int, db: AsyncSession = Depends(get_db)):
    service = AttendanceService(db)
    try:
        return await service.list_corrections(tenant_id, emp_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/correction/approve")
async def approve_correction(payload: ApproveCorrectionPayload, db: AsyncSession = Depends(get_db)):
    service = AttendanceService(db)
    try:
        return await service.approve_correction(payload.correction_id, payload.approver_email, payload.approved)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
