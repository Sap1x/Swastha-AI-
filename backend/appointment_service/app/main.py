from fastapi import FastAPI
from datetime import datetime
from contextlib import asynccontextmanager
from .routes import appointment_routes
from .db.database import engine, Base

Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Appointment Service starting...")
    yield
    print("Appointment Service shutting down...")

app = FastAPI(
    title="SwasthaAI Appointment Service",
    description="Appointment booking, management, and scheduling",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(appointment_routes.router, prefix="/appointment", tags=["Appointments"])

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "appointment-service",
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
