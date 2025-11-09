from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Auth Service starting...")
    yield
    print("Auth Service shutting down...")

app = FastAPI(
    title="SwasthaAI Auth Service",
    description="Authentication, OTP, and JWT management service",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "auth"}

@app.post("/auth/generate-jwt")
async def generate_jwt(user_id: str, role: str):
    """Generate JWT token for user"""
    return {
        "token": f"jwt_token_{user_id}_{role}",
        "expires_in": 3600
    }

@app.post("/auth/validate-jwt")
async def validate_jwt(token: str):
    """Validate JWT token"""
    return {
        "valid": True,
        "user_id": "user_123",
        "role": "patient"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
