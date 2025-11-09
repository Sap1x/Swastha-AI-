from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    name: str
    role: str  # 'patient', 'doctor', 'admin'

class UserCreate(UserBase):
    password: str

class User(UserBase):
    user_id: str
    created_at: datetime
    updated_at: datetime

class PatientProfile(BaseModel):
    user_id: str
    date_of_birth: Optional[str]
    gender: Optional[str]
    blood_type: Optional[str]
    allergies: Optional[list]
    medical_history: Optional[str]

class DoctorProfile(BaseModel):
    user_id: str
    specialty: str
    license_number: str
    experience_years: int
    bio: Optional[str]
    verified: bool
