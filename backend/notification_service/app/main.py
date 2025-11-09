from fastapi import FastAPI
from datetime import datetime
from contextlib import asynccontextmanager
from .routes import notification_routes

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Notification Service starting...")
    yield
    print("Notification Service shutting down...")

app = FastAPI(
    title="SwasthaAI Notification Service",
    description="Email, SMS, and in-app notifications",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(notification_routes.router, prefix="/notification", tags=["Notifications"])

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "notification-service",
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
