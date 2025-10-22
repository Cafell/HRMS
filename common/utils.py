from typing import Any
from fastapi.responses import JSONResponse

def success_response(data: Any, message: str = "OK"):
    return JSONResponse(status_code=200, content={"success": True, "message": message, "data": data})

def error_response(message: str, code: int = 400):
    return JSONResponse(status_code=code, content={"success": False, "message": message, "data": None})
