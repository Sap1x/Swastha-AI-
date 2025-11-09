from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from datetime import datetime, timedelta
import os
from contextlib import asynccontextmanager

from .routes import auth_routes
from .utils.jwt_utils import create_access_token, verify_token
from .utils.otp_utils import OTPManager
from .models.user import User, UserCreate
from .db.database import engine, Base

Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Auth Service starting...")
    yield
    print("Auth Service shutting down...")

app = FastAPI(
    title="SwasthaAI Auth Service",
    description="Comprehensive authentication service with JWT and OTP support",
    version="1.0.0",
    lifespan=lifespan
)

# Include auth routes
app.include_router(auth_routes.router, prefix="/auth", tags=["Authentication"])

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "auth-service",
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
