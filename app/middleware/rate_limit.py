# app/middleware/rate_limit.py

import time
from fastapi import HTTPException, status, Request

RATE_LIMIT = 50  # requests
WINDOW = 60      # seconds

clients = {}

class RateLimitMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope, receive=receive)
        client_ip = request.client.host
        now = time.time()

        if client_ip not in clients:
            clients[client_ip] = []

        clients[client_ip] = [t for t in clients[client_ip] if now - t < WINDOW]

        if len(clients[client_ip]) >= RATE_LIMIT:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded"
            )

        clients[client_ip].append(now)

        await self.app(scope, receive, send)
