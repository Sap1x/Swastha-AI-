from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from uuid import uuid4

from ..utils.email_service import send_email
from ..utils.sms_service import send_sms

router = APIRouter()

class EmailNotification(BaseModel):
    recipient: EmailStr
    subject: str
    body: str
    template: Optional[str] = None
    template_data: Optional[dict] = None

class SMSNotification(BaseModel):
    phone: str
    message: str

class PushNotification(BaseModel):
    user_id: str
    title: str
    message: str
    data: Optional[dict] = None

class NotificationResponse(BaseModel):
    notification_id: str
    status: str
    timestamp: str

@router.post("/send-email", response_model=NotificationResponse)
async def send_email_notification(notification: EmailNotification):
    """
    Send email notification
    """
    try:
        notification_id = str(uuid4())
        
        # In production, use SendGrid, AWS SES, or similar
        result = send_email(
            to=notification.recipient,
            subject=notification.subject,
            body=notification.body,
            template=notification.template,
            template_data=notification.template_data
        )
        
        return {
            "notification_id": notification_id,
            "status": "sent",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send-sms", response_model=NotificationResponse)
async def send_sms_notification(notification: SMSNotification):
    """
    Send SMS notification via Twilio
    """
    try:
        notification_id = str(uuid4())
        
        # In production, use Twilio API
        result = send_sms(
            phone=notification.phone,
            message=notification.message
        )
        
        return {
            "notification_id": notification_id,
            "status": "sent",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send-push", response_model=NotificationResponse)
async def send_push_notification(notification: PushNotification):
    """
    Send push notification to user
    """
    try:
        notification_id = str(uuid4())
        
        # In production, use Firebase Cloud Messaging or similar
        
        return {
            "notification_id": notification_id,
            "status": "sent",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/appointment-reminder")
async def send_appointment_reminder(appointment_id: str, patient_id: str, doctor_name: str, appointment_time: str):
    """
    Send appointment reminder to patient
    """
    notification_id = str(uuid4())
    
    message = f"Reminder: Your appointment with {doctor_name} is at {appointment_time}"
    
    return {
        "notification_id": notification_id,
        "message": message,
        "status": "sent",
        "timestamp": datetime.utcnow().isoformat()
    }

@router.post("/otp-email")
async def send_otp_email(email: str, otp: str):
    """
    Send OTP via email for authentication
    """
    notification_id = str(uuid4())
    
    subject = "SwasthaAI Verification Code"
    body = f"Your verification code is: {otp}. Valid for 10 minutes."
    
    try:
        send_email(to=email, subject=subject, body=body)
        
        return {
            "notification_id": notification_id,
            "status": "sent",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/prescription-ready")
async def send_prescription_notification(patient_id: str, doctor_name: str, email: str):
    """
    Notify patient that prescription is ready
    """
    notification_id = str(uuid4())
    
    subject = "Prescription Ready - SwasthaAI"
    body = f"Dr. {doctor_name} has uploaded your prescription. Please check your account."
    
    try:
        send_email(to=email, subject=subject, body=body)
        
        return {
            "notification_id": notification_id,
            "status": "sent",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/notifications/{user_id}")
async def get_user_notifications(user_id: str):
    """
    Get all notifications for a user
    """
    # Mock implementation - in production, fetch from database
    return {
        "user_id": user_id,
        "notifications": [
            {
                "notification_id": "notif_1",
                "type": "appointment_reminder",
                "title": "Appointment Reminder",
                "message": "Your appointment with Dr. Raj Kumar is tomorrow at 2:30 PM",
                "read": False,
                "created_at": datetime.utcnow().isoformat()
            },
            {
                "notification_id": "notif_2",
                "type": "prescription_ready",
                "title": "Prescription Ready",
                "message": "Your prescription has been uploaded",
                "read": True,
                "created_at": datetime.utcnow().isoformat()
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
        "status": "read"
    }
