from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core_hr.services.payroll_masters_service import PayrollMastersService
from common.db import get_db
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

# Payloads
class SalaryStructurePayload(BaseModel):
    tenant_id: int
    employee_id: int
    basic_salary: float = 0
    hra_percentage: float = 0
    transport_allowance: float = 0
    other_allowances: float = 0
    is_active: bool = True

class LeaveBalancePayload(BaseModel):
    tenant_id: int
    emp_id: int
    leave_type_id: int
    balance: float = 0

class LeavePolicyPayload(BaseModel):
    tenant_id: int
    leave_type_id: int
    accrual_per_month: float = 0
    max_balance: float = 0
    carry_forward_limit: float = 0
    probation_months: int = 0
    effective_from: Optional[str] = None

class StatutoryRulePayload(BaseModel):
    tenant_id: Optional[int] = None
    country: str
    pf_employee_percent: float = 0
    pf_employer_percent: float = 0
    esi_employee_percent: float = 0
    esi_employer_percent: float = 0
    tds_threshold: Optional[float] = None

# SalaryStructure Endpoints
@router.get("/salary_structures")
async def list_salary_structures(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.list_salary_structures(tenant_id)

@router.post("/salary_structures")
async def create_salary_structure(payload: SalaryStructurePayload, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.create_salary_structure(payload.dict())

# LeaveBalance Endpoints
@router.get("/leave_balances")
async def list_leave_balances(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.list_leave_balances(tenant_id)

@router.post("/leave_balances")
async def create_leave_balance(payload: LeaveBalancePayload, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.create_leave_balance(payload.dict())

# LeavePolicy Endpoints
@router.get("/leave_policies")
async def list_leave_policies(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.list_leave_policies(tenant_id)

@router.post("/leave_policies")
async def create_leave_policy(payload: LeavePolicyPayload, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.create_leave_policy(payload.dict())

# StatutoryRule Endpoints
@router.get("/statutory_rules")
async def list_statutory_rules(tenant_id: Optional[int] = None, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.list_statutory_rules(tenant_id)

@router.post("/statutory_rules")
async def create_statutory_rule(payload: StatutoryRulePayload, db: AsyncSession = Depends(get_db)):
    service = PayrollMastersService(db)
    return await service.create_statutory_rule(payload.dict())
