# leave/routes.py
from fastapi import APIRouter
from leave.controllers.leave_controller import router as leave_controller_router

router = APIRouter()
router.include_router(leave_controller_router)
