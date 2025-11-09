from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class NotificationCreate(BaseModel):
    user_id: str
    notification_type: str  # 'appointment_reminder', 'message', 'prescription'
    title: str
    message: str
    data: Optional[dict] = None

class NotificationResponse(BaseModel):
    notification_id: str
    user_id: str
    notification_type: str
    title: str
    message: str
    read: bool

@router.post("/send")
async def send_notification(notification: NotificationCreate):
    """
    Send notification to user
    Supports SMS, Email, and in-app notifications
    """
    return {
        "notification_id": "notif_123",
        "status": "sent",
        "delivery_channel": "email"
    }

@router.get("/notifications/{user_id}")
async def get_user_notifications(user_id: str):
    """
    Get all notifications for a user
    """
    return {
        "notifications": [
            {
                "notification_id": "notif_123",
                "notification_type": "appointment_reminder",
                "title": "Appointment Reminder",
                "message": "Your appointment with Dr. Raj Kumar is tomorrow at 2:30 PM",
                "read": False,
                "created_at": "2025-11-09T10:00:00Z"
            },
            {
                "notification_id": "notif_124",
                "notification_type": "message",
                "title": "New Message",
                "message": "Dr. Sarah Johnson sent you a message",
                "read": True,
                "created_at": "2025-11-08T15:30:00Z"
            }
        ]
    }

@router.post("/notifications/{notification_id}/read")
async def mark_notification_read(notification_id: str):
    """
    Mark notification as read
    """
    return {
        "notification_id": notification_id,
        "status": "marked_read"
    }

@router.post("/send-otp")
async def send_otp_notification(user_id: str, email: str):
    """
    Send OTP via email or SMS
    """
    return {
        "status": "otp_sent",
        "delivery_method": "email",
        "masked_email": email[:3] + "****"
    }

@router.post("/send-appointment-reminder")
async def send_appointment_reminder(appointment_id: str, user_id: str):
    """
    Send appointment reminder notification
    """
    return {
        "status": "reminder_sent",
        "appointment_id": appointment_id,
        "user_id": user_id
    }
