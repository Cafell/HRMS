from fastapi import APIRouter
from core_hr.controllers.core_hr_controller import router as core_hr_controller

api_router = APIRouter()
api_router.include_router(core_hr_controller, prefix="", tags=["Core HR"])


#GET    /api/v1/core_hr/employees
#GET    /api/v1/core_hr/employees/{emp_id}
#POST   /api/v1/core_hr/employee