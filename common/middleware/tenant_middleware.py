from fastapi import Request
from fastapi.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

class TenantMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)
    async def dispatch(self, request: Request, call_next):
        tenant = request.headers.get("X-Tenant-Id")
        try:
            request.state.tenant_id = int(tenant) if tenant else None
        except Exception:
            request.state.tenant_id = None
        response = await call_next(request)
        return response
