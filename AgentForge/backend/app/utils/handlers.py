from fastapi import Request
from fastapi.responses import JSONResponse

from app.utils.errors import AppError


async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse({"error": {"code": exc.code, "message": exc.message}}, status_code=exc.status)
