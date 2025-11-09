from datetime import datetime, timedelta
from typing import List

def get_available_slots(doctor_id: str, date: str) -> List[str]:
    """
    Get available time slots for a doctor
    Mock implementation - in production would query database
    """
    # Doctor availability: 9 AM to 5 PM, 30-min slots
    slots = []
    start_hour = 9
    end_hour = 17
    
    for hour in range(start_hour, end_hour):
        for minute in [0, 30]:
            slot_time = f"{hour:02d}:{minute:02d}"
            slots.append(slot_time)
    
    return slots

def is_valid_slot(doctor_id: str, date: str, time: str, db = None) -> bool:
    """
    Check if time slot is available for booking
    """
    # Mock implementation - always returns True
    # In production, would check against booked appointments
    try:
        # Validate time format
        datetime.strptime(time, "%H:%M")
        
        # Validate business hours (9 AM - 5 PM)
        hour = int(time.split(":")[0])
        if hour < 9 or hour >= 17:
            return False
        
        return True
    except:
        return False

def get_next_available_slot(doctor_id: str, start_date: str = None) -> str:
    """
    Get the next available appointment slot for a doctor
    """
    if not start_date:
        start_date = datetime.utcnow().strftime("%Y-%m-%d")
    
    # Mock: next available is tomorrow at 10 AM
    next_date = (datetime.strptime(start_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
    return f"{next_date} 10:00"
