from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from app.api.health import router as health_router
from app.api.todo import router as todo_router
from app.models import user, todo
from app.core.exceptions import AppException
from app.middleware.error_handler import app_exception_handler, generic_exception_handler
from app.middleware.logging_middleware import log_requests

app = FastAPI()

app.add_middleware(BaseHTTPMiddleware, dispatch=log_requests)
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.include_router(health_router)
app.include_router(todo_router)