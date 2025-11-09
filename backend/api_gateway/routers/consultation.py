from fastapi import APIRouter, WebSocket
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class ChatMessage(BaseModel):
    sender_id: str
    receiver_id: str
    message: str
    timestamp: Optional[str] = None

class VideoSignaling(BaseModel):
    from_user: str
    to_user: str
    signal_type: str  # 'offer', 'answer', 'ice-candidate'
    data: dict

@router.post("/chat/send")
async def send_message(msg: ChatMessage):
    """
    Send chat message between patient and doctor
    """
    return {
        "message_id": "msg_123",
        "status": "delivered",
        "timestamp": "2025-11-09T10:30:00Z"
    }

@router.get("/chat/history/{patient_id}/{doctor_id}")
async def get_chat_history(patient_id: str, doctor_id: str):
    """
    Get chat history between patient and doctor
    """
    return {
        "messages": [
            {
                "sender_id": patient_id,
                "message": "Hello, I have a headache",
                "timestamp": "2025-11-09T09:00:00Z"
            },
            {
                "sender_id": doctor_id,
                "message": "When did it start?",
                "timestamp": "2025-11-09T09:05:00Z"
            }
        ]
    }

@router.post("/video/initiate")
async def initiate_video_call(call_data: dict):
    """
    Initiate video call between users
    """
    return {
        "call_id": "call_123",
        "status": "initiated",
        "signaling_server": "wss://signals.swasthaai.com"
    }

@router.post("/video/signal")
async def video_signal(signal: VideoSignaling):
    """
    Send WebRTC signaling data for video calls
    """
    return {
        "status": "signal_forwarded",
        "from": signal.from_user,
        "to": signal.to_user
    }

@router.get("/video/call/{call_id}")
async def get_call_status(call_id: str):
    """
    Get video call status
    """
    return {
        "call_id": call_id,
        "status": "active",
        "duration": "12:30",
        "participants": ["patient_123", "doc_456"]
    }

@router.post("/video/end/{call_id}")
async def end_video_call(call_id: str):
    """
    End video call
    """
    return {
        "call_id": call_id,
        "status": "ended",
        "duration": "15:45"
    }
