from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

router = APIRouter()

class AppointmentCreate(BaseModel):
    patient_id: str
    doctor_id: str
    appointment_date: str
    appointment_time: str
    consultation_type: str  # 'chat', 'video', 'in-person'
    reason: Optional[str] = None

class AppointmentResponse(BaseModel):
    appointment_id: str
    patient_id: str
    doctor_id: str
    appointment_date: str
    appointment_time: str
    status: str
    consultation_type: str

@router.post("/book", response_model=AppointmentResponse)
async def book_appointment(request: AppointmentCreate):
    """
    Book a new appointment with doctor
    """
    return {
        "appointment_id": "apt_123",
        "patient_id": request.patient_id,
        "doctor_id": request.doctor_id,
        "appointment_date": request.appointment_date,
        "appointment_time": request.appointment_time,
        "status": "confirmed",
        "consultation_type": request.consultation_type
    }

@router.get("/appointments/{user_id}")
async def get_user_appointments(user_id: str):
    """
    Get all appointments for a user (patient or doctor)
    """
    return {
        "appointments": [
            {
                "appointment_id": "apt_123",
                "doctor_id": "doc_456",
                "doctor_name": "Dr. Raj Kumar",
                "appointment_date": "2025-11-15",
                "appointment_time": "2:30 PM",
                "status": "confirmed",
                "consultation_type": "video"
            },
            {
                "appointment_id": "apt_124",
                "doctor_id": "doc_789",
                "doctor_name": "Dr. Sarah Johnson",
                "appointment_date": "2025-11-20",
                "appointment_time": "10:00 AM",
                "status": "pending",
                "consultation_type": "chat"
            }
        ]
    }

@router.get("/appointment/{appointment_id}")
async def get_appointment(appointment_id: str):
    """
    Get appointment details
    """
    return {
        "appointment_id": appointment_id,
        "patient_id": "patient_123",
        "doctor_id": "doc_456",
        "appointment_date": "2025-11-15",
        "appointment_time": "2:30 PM",
        "status": "confirmed",
        "consultation_type": "video",
        "notes": "Follow-up consultation"
    }

@router.put("/appointment/{appointment_id}")
async def update_appointment(appointment_id: str, updates: dict):
    """
    Update appointment details
    """
    return {
        "message": "Appointment updated",
        "appointment_id": appointment_id,
        **updates
    }

@router.delete("/appointment/{appointment_id}")
async def cancel_appointment(appointment_id: str):
    """
    Cancel an appointment
    """
    return {
        "message": "Appointment cancelled",
        "appointment_id": appointment_id,
        "status": "cancelled"
    }

@router.post("/appointment/{appointment_id}/approve")
async def approve_appointment(appointment_id: str):
    """
    Doctor approves appointment (used by doctors)
    """
    return {
        "message": "Appointment approved",
        "appointment_id": appointment_id,
        "status": "approved"
    }
