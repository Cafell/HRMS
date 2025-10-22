from fastapi import APIRouter
from attendance.controllers.attendance_controller import router as attendance_controller

api_router = APIRouter()
api_router.include_router(attendance_controller, prefix="", tags=["Attendance"])

#POST   /api/v1/attendance/mark
#POST   /api/v1/attendance/correction/request
#GET    /api/v1/attendance/correction/list
#POST   /api/v1/attendance/correction/approve