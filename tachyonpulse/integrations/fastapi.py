from time import perf_counter
from starlette.middleware.base import BaseHTTPMiddleware


class TachyonPulseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = perf_counter()

        response = await call_next(request)

        duration_ms = (perf_counter() - start) * 1000
        response.headers["X-Execution-Time-Ms"] = (
            f"{duration_ms:.3f}"
        )

        return response