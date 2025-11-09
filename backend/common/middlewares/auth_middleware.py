from fastapi import Request, HTTPException
from typing import Callable
import jwt
from functools import wraps

async def verify_token(request: Request, call_next: Callable):
    """Middleware to verify JWT token"""
    token = request.headers.get("Authorization")
    
    if not token:
        if request.url.path.startswith("/api/auth/login") or \
           request.url.path.startswith("/api/auth/signup"):
            return await call_next(request)
    
    try:
        # Mock token verification - replace with actual JWT validation
        if token and token.startswith("Bearer "):
            request.state.user = {"user_id": "user_123", "role": "patient"}
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    return await call_next(request)
