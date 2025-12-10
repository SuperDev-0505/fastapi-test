import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        path = request.url.path
        
        response = await call_next(request)
        
        execution_time = time.time() - start_time
        
        status_code = response.status_code
        
        logger.info(
            f"Path: {path} | "
            f"Execution Time: {execution_time:.4f}s | "
            f"Status Code: {status_code}"
        )
        
        return response

