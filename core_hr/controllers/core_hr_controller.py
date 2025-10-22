from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from core_hr.services.core_hr_service import CoreHRService
from common.db import get_db
from pydantic import BaseModel

router = APIRouter()

class EmployeePayload(BaseModel):
    tenant_id: int
    employee_code: str
    first_name: str
    last_name: str
    email: str
    dept_id: int
    designation_id: int

@router.get("/employees/{emp_id}")
async def get_employee(emp_id: int, db: AsyncSession = Depends(get_db)):
    service = CoreHRService(db)
    try:
        return await service.get_employee(emp_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/employees")
async def list_employees(tenant_id: int, db: AsyncSession = Depends(get_db)):
    service = CoreHRService(db)
    return await service.list_employees(tenant_id)

@router.post("/employees")
async def create_employee(payload: EmployeePayload, db: AsyncSession = Depends(get_db)):
    service = CoreHRService(db)
    return await service.create_employee(payload.dict())
