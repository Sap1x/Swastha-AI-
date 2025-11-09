from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
from uuid import uuid4
from sqlalchemy.orm import Session

from ..db.database import get_db
from ..models.appointment import Appointment
from ..utils.slot_utils import get_available_slots, is_valid_slot

router = APIRouter()

class AppointmentCreate(BaseModel):
    patient_id: str
    doctor_id: str
    appointment_date: str  # YYYY-MM-DD
    appointment_time: str  # HH:MM
    consultation_type: str  # 'chat', 'video', 'in-person'
    reason: Optional[str] = None
    notes: Optional[str] = None

class AppointmentUpdate(BaseModel):
    appointment_date: Optional[str] = None
    appointment_time: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class AppointmentResponse(BaseModel):
    appointment_id: str
    patient_id: str
    doctor_id: str
    appointment_date: str
    appointment_time: str
    status: str
    consultation_type: str
    created_at: str
    
    class Config:
        from_attributes = True

@router.post("/book", response_model=AppointmentResponse)
async def book_appointment(request: AppointmentCreate, db: Session = Depends(get_db)):
    """
    Book a new appointment with a doctor
    Validates slot availability and returns confirmation
    """
    try:
        # Validate date is not in past
        appointment_datetime = datetime.strptime(f"{request.appointment_date} {request.appointment_time}", "%Y-%m-%d %H:%M")
        if appointment_datetime < datetime.utcnow():
            raise HTTPException(status_code=400, detail="Cannot book appointment in the past")
        
        # Check if slot is available
        if not is_valid_slot(request.doctor_id, request.appointment_date, request.appointment_time, db):
            raise HTTPException(status_code=409, detail="Time slot not available")
        
        # Create appointment
        appointment_id = str(uuid4())
        appointment = Appointment(
            appointment_id=appointment_id,
            patient_id=request.patient_id,
            doctor_id=request.doctor_id,
            appointment_date=request.appointment_date,
            appointment_time=request.appointment_time,
            consultation_type=request.consultation_type,
            reason=request.reason,
            notes=request.notes,
            status="confirmed",
            created_at=datetime.utcnow()
        )
        
        db.add(appointment)
        db.commit()
        db.refresh(appointment)
        
        return AppointmentResponse(
            appointment_id=appointment.appointment_id,
            patient_id=appointment.patient_id,
            doctor_id=appointment.doctor_id,
            appointment_date=appointment.appointment_date,
            appointment_time=appointment.appointment_time,
            status=appointment.status,
            consultation_type=appointment.consultation_type,
            created_at=appointment.created_at.isoformat()
        )
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/user/{user_id}")
async def get_user_appointments(user_id: str, role: str = "patient", db: Session = Depends(get_db)):
    """
    Get all appointments for a user (patient or doctor)
    """
    try:
        if role == "patient":
            appointments = db.query(Appointment).filter(Appointment.patient_id == user_id).all()
        elif role == "doctor":
            appointments = db.query(Appointment).filter(Appointment.doctor_id == user_id).all()
        else:
            raise HTTPException(status_code=400, detail="Invalid role")
        
        return {
            "user_id": user_id,
            "appointments": [
                {
                    "appointment_id": apt.appointment_id,
                    "patient_id": apt.patient_id,
                    "doctor_id": apt.doctor_id,
                    "appointment_date": apt.appointment_date,
                    "appointment_time": apt.appointment_time,
                    "status": apt.status,
                    "consultation_type": apt.consultation_type,
                    "created_at": apt.created_at.isoformat()
                }
                for apt in appointments
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/upcoming/{user_id}")
async def get_upcoming_appointments(user_id: str, role: str = "patient", db: Session = Depends(get_db)):
    """
    Get upcoming appointments (next 30 days)
    """
    try:
        now = datetime.utcnow()
        future_date = now + timedelta(days=30)
        
        if role == "patient":
            appointments = db.query(Appointment).filter(
                Appointment.patient_id == user_id,
                Appointment.appointment_date >= now.strftime("%Y-%m-%d"),
                Appointment.appointment_date <= future_date.strftime("%Y-%m-%d")
            ).all()
        else:
            appointments = db.query(Appointment).filter(
                Appointment.doctor_id == user_id,
                Appointment.appointment_date >= now.strftime("%Y-%m-%d"),
                Appointment.appointment_date <= future_date.strftime("%Y-%m-%d")
            ).all()
        
        return {
            "upcoming_count": len(appointments),
            "appointments": [
                {
                    "appointment_id": apt.appointment_id,
                    "appointment_date": apt.appointment_date,
                    "appointment_time": apt.appointment_time,
                    "status": apt.status,
                    "consultation_type": apt.consultation_type
                }
                for apt in appointments
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/appointment/{appointment_id}")
async def get_appointment(appointment_id: str, db: Session = Depends(get_db)):
    """
    Get appointment details
    """
    try:
        appointment = db.query(Appointment).filter(Appointment.appointment_id == appointment_id).first()
        
        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found")
        
        return {
            "appointment_id": appointment.appointment_id,
            "patient_id": appointment.patient_id,
            "doctor_id": appointment.doctor_id,
            "appointment_date": appointment.appointment_date,
            "appointment_time": appointment.appointment_time,
            "status": appointment.status,
            "consultation_type": appointment.consultation_type,
            "reason": appointment.reason,
            "notes": appointment.notes,
            "created_at": appointment.created_at.isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/appointment/{appointment_id}")
async def update_appointment(appointment_id: str, updates: AppointmentUpdate, db: Session = Depends(get_db)):
    """
    Update appointment details (reschedule, add notes, etc.)
    """
    try:
        appointment = db.query(Appointment).filter(Appointment.appointment_id == appointment_id).first()
        
        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found")
        
        # Update fields
        if updates.appointment_date:
            appointment.appointment_date = updates.appointment_date
        if updates.appointment_time:
            appointment.appointment_time = updates.appointment_time
        if updates.status:
            appointment.status = updates.status
        if updates.notes:
            appointment.notes = updates.notes
        
        appointment.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(appointment)
        
        return {
            "message": "Appointment updated",
            "appointment_id": appointment.appointment_id,
            "status": appointment.status
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/appointment/{appointment_id}")
async def cancel_appointment(appointment_id: str, reason: Optional[str] = None, db: Session = Depends(get_db)):
    """
    Cancel an appointment
    """
    try:
        appointment = db.query(Appointment).filter(Appointment.appointment_id == appointment_id).first()
        
        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found")
        
        appointment.status = "cancelled"
        appointment.notes = reason or appointment.notes
        appointment.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "message": "Appointment cancelled",
            "appointment_id": appointment.appointment_id
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/appointment/{appointment_id}/approve")
async def approve_appointment(appointment_id: str, db: Session = Depends(get_db)):
    """
    Doctor approves appointment
    """
    try:
        appointment = db.query(Appointment).filter(Appointment.appointment_id == appointment_id).first()
        
        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found")
        
        appointment.status = "approved"
        appointment.updated_at = datetime.utcnow()
        db.commit()
        
        return {
            "message": "Appointment approved",
            "appointment_id": appointment.appointment_id,
            "status": appointment.status
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/doctor/{doctor_id}/availability")
async def get_doctor_availability(doctor_id: str, date: str):
    """
    Get available time slots for a doctor on given date
    """
    try:
        available_slots = get_available_slots(doctor_id, date)
        
        return {
            "doctor_id": doctor_id,
            "date": date,
            "available_slots": available_slots,
            "total_slots": len(available_slots)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
