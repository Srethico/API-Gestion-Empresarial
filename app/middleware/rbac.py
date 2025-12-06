# app/middleware/rbac.py
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import status
from app.core.security import decode_token
from jose import JWTError

class RBACMiddleware:
    def __init__(self, app, protected_routes=None):
        self.app = app
        self.protected_routes = protected_routes or {}

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope, receive=receive)
        path = request.url.path
        method = request.method.upper()
        required_role = self.protected_routes.get((path, method))
        if not required_role:
            return await self.app(scope, receive, send)

        # Check Authorization header
        auth = request.headers.get("Authorization")
        if not auth or not auth.lower().startswith("bearer "):
            return JSONResponse(status_code=status.HTTP_401_UNAUTHORIZED, content={"detail": "Missing token"})

        token = auth.split(" ", 1)[1]
        try:
            payload = decode_token(token)
            roles = payload.get("roles", [])
            if required_role not in roles:
                return JSONResponse(status_code=status.HTTP_403_FORBIDDEN, content={"detail": "Forbidden"})
        except JWTError:
            return JSONResponse(status_code=status.HTTP_401_UNAUTHORIZED, content={"detail": "Invalid token"})
        return await self.app(scope, receive, send)
