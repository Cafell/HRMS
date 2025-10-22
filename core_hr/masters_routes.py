from fastapi import APIRouter
from core_hr.controllers.masters_controller import router as masters_controller

api_router = APIRouter()
api_router.include_router(masters_controller, prefix="", tags=["Masters"])

#GET /api/v1/masters/tenants → list tenants

#POST /api/v1/masters/tenants → create tenant

#GET /api/v1/masters/departments → list departments

#POST /api/v1/masters/departments → create department

#GET /api/v1/masters/designations → list designations

#POST /api/v1/masters/designations → create designation