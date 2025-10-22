import uvicorn
from fastapi import FastAPI
from common.config import settings
from common.middleware.tenant_middleware import TenantMiddleware

# import module routers (some may be absent in minimal scaffold)
try:
    from core_hr.routes import api_router as core_hr_router
except Exception:
    core_hr_router = None
try:
    from attendance.routes import router as attendance_router
except Exception:
    attendance_router = None
try:
    from leave.routes import api_router as leave_router
except Exception:
    leave_router = None
try:
    from payroll.routes import api_router as payroll_router
except Exception:
    payroll_router = None
try:
    from assets.routes import api_router as assets_router
except Exception:
    assets_router = None
try:
    from reports.routes import router as reports_router
except Exception:
    reports_router = None

try:
    from core_hr.routes.masters_routes import api_router as masters_router
except Exception:
    masters_router = None
    try:
    from core_hr.routes.payroll_masters_routes import api_router as payroll_masters_router
except Exception:
    payroll_masters_router = None

app = FastAPI(title='HRMS Backend', version='0.1.0')

app.add_middleware(TenantMiddleware)

if core_hr_router:
    app.include_router(core_hr_router, prefix='/api/v1/core_hr')
if attendance_router:
    app.include_router(attendance_router, prefix='/api/v1/attendance')
if leave_router:
    app.include_router(leave_router, prefix='/api/v1/leave')
if payroll_router:
    app.include_router(payroll_router, prefix='/api/v1/payroll')
if assets_router:
    app.include_router(assets_router, prefix='/api/v1/assets')
if reports_router:
    app.include_router(reports_router, prefix='/api/v1')
if masters_router:
    app.include_router(masters_router, prefix='/api/v1/masters')
if payroll_masters_router:
    app.include_router(payroll_masters_router, prefix='/api/v1/payroll_masters')




@app.get('/health')
def health():
    return {'status': 'ok'}

if __name__ == '__main__':
    uvicorn.run('main:app', host=settings.app_host, port=settings.app_port, reload=True)
