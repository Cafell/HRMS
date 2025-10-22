from fastapi import APIRouter
from core_hr.controllers.payroll_masters_controller import router as payroll_controller

api_router = APIRouter()
api_router.include_router(payroll_controller, prefix="", tags=["Payroll Masters"])


#SalaryStructure → /api/v1/payroll_masters/salary_structures

#LeaveBalance → /api/v1/payroll_masters/leave_balances

#LeavePolicy → /api/v1/payroll_masters/leave_policies

#StatutoryRule → /api/v1/payroll_masters/statutory_rules