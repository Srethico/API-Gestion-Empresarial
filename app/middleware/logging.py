# app/middleware/logging.py

import time
from fastapi import Request

class LoggingMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):

        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        start = time.time()

        request = Request(scope, receive=receive)

        print(f"[REQUEST] {request.method} {request.url}")

        async def send_wrapper(response):
            duration = time.time() - start
            print(f"[RESPONSE] {request.url} - {duration:.3f}s")

            await send(response)

        await self.app(scope, receive, send_wrapper)
