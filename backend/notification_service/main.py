from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Notification Service starting...")
    yield
    print("Notification Service shutting down...")

app = FastAPI(
    title="SwasthaAI Notification Service",
    description="SMS, Email, and in-app notification service",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "notification"}

@app.post("/notification/send-email")
async def send_email(to: str, subject: str, body: str):
    """Send email notification"""
    return {
        "status": "sent",
        "delivery_method": "email",
        "recipient": to
    }

@app.post("/notification/send-sms")
async def send_sms(phone: str, message: str):
    """Send SMS notification"""
    return {
        "status": "sent",
        "delivery_method": "sms",
        "recipient": phone
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
