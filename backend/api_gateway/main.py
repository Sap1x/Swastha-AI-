from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .routers import auth, ai, appointment, consultation, notification

# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("SwasthaAI API Gateway starting...")
    yield
    # Shutdown
    print("SwasthaAI API Gateway shutting down...")

app = FastAPI(
    title="SwasthaAI API Gateway",
    description="Central API gateway for healthcare consultation platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI"])
app.include_router(appointment.router, prefix="/api/appointment", tags=["Appointments"])
app.include_router(consultation.router, prefix="/api/consultation", tags=["Consultation"])
app.include_router(notification.router, prefix="/api/notification", tags=["Notifications"])

@app.get("/")
async def root():
    return {
        "message": "SwasthaAI API Gateway",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
