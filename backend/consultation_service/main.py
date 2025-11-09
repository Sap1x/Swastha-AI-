from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from contextlib import asynccontextmanager
from typing import Dict, List
import json

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Consultation Service starting...")
    app.state.active_chats = {}
    app.state.active_calls = {}
    yield
    print("Consultation Service shutting down...")

app = FastAPI(
    title="SwasthaAI Consultation Service",
    description="Real-time chat and video consultation service",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "consultation-service",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.post("/chat/start")
async def start_chat(patient_id: str, doctor_id: str):
    """
    Initiate new chat session
    """
    from uuid import uuid4
    chat_id = str(uuid4())
    
    return {
        "chat_id": chat_id,
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "status": "active",
        "created_at": datetime.utcnow().isoformat()
    }

@app.post("/chat/{chat_id}/send")
async def send_message(chat_id: str, sender_id: str, message: str):
    """
    Send message in chat session
    """
    return {
        "message_id": f"msg_{datetime.utcnow().timestamp()}",
        "chat_id": chat_id,
        "sender_id": sender_id,
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "status": "delivered"
    }

@app.get("/chat/{chat_id}/history")
async def get_chat_history(chat_id: str, limit: int = 50):
    """
    Get chat history
    """
    return {
        "chat_id": chat_id,
        "messages": [
            {
                "sender_id": "patient_123",
                "message": "Hello doctor, I have a headache",
                "timestamp": datetime.utcnow().isoformat()
            },
            {
                "sender_id": "doctor_456",
                "message": "When did it start?",
                "timestamp": datetime.utcnow().isoformat()
            }
        ]
    }

@app.post("/video/initiate")
async def initiate_video_call(caller_id: str, receiver_id: str):
    """
    Initiate video call
    """
    from uuid import uuid4
    call_id = str(uuid4())
    
    return {
        "call_id": call_id,
        "caller_id": caller_id,
        "receiver_id": receiver_id,
        "status": "initiated",
        "signaling_server": "wss://signals.swasthaai.com",
        "created_at": datetime.utcnow().isoformat()
    }

@app.post("/video/{call_id}/signal")
async def send_webrtc_signal(call_id: str, signal_type: str, data: dict):
    """
    Send WebRTC signaling data (offer/answer/ice-candidate)
    """
    return {
        "call_id": call_id,
        "signal_type": signal_type,
        "status": "forwarded",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.post("/video/{call_id}/accept")
async def accept_video_call(call_id: str, receiver_id: str):
    """
    Accept incoming video call
    """
    return {
        "call_id": call_id,
        "status": "accepted",
        "receiver_id": receiver_id,
        "timestamp": datetime.utcnow().isoformat()
    }

@app.post("/video/{call_id}/end")
async def end_video_call(call_id: str, duration_seconds: int = 0):
    """
    End video call
    """
    return {
        "call_id": call_id,
        "status": "ended",
        "duration_seconds": duration_seconds,
        "ended_at": datetime.utcnow().isoformat()
    }

@app.get("/video/{call_id}/status")
async def get_call_status(call_id: str):
    """
    Get video call status
    """
    return {
        "call_id": call_id,
        "status": "active",
        "participants": ["patient_123", "doctor_456"],
        "duration_seconds": 120
    }

@app.post("/prescription/upload")
async def upload_prescription(doctor_id: str, patient_id: str, prescription_data: dict):
    """
    Upload prescription from doctor to patient
    """
    from uuid import uuid4
    
    return {
        "prescription_id": str(uuid4()),
        "doctor_id": doctor_id,
        "patient_id": patient_id,
        "status": "uploaded",
        "created_at": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
