from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Appointment Service starting...")
    yield
    print("Appointment Service shutting down...")

app = FastAPI(
    title="SwasthaAI Appointment Service",
    description="Appointment booking and management service",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "appointment"}

@app.post("/appointment/book")
async def book_appointment(patient_id: str, doctor_id: str, date: str, time: str):
    """Book appointment"""
    return {
        "appointment_id": "apt_123",
        "status": "confirmed",
        "date": date,
        "time": time
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
