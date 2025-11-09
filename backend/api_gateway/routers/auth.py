from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class LoginRequest(BaseModel):
    email: str
    password: str

class SignupRequest(BaseModel):
    name: str
    email: str
    password: str
    role: str  # 'patient' or 'doctor'

class OTPRequest(BaseModel):
    email: str
    phone: Optional[str] = None

class OTPVerifyRequest(BaseModel):
    email: str
    otp: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user_id: str
    role: str

@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    User login endpoint
    Returns JWT token for authenticated users
    """
    # Mock authentication
    if request.email == "demo@example.com" and request.password == "password123":
        return {
            "access_token": "mock_jwt_token_" + request.email,
            "token_type": "bearer",
            "user_id": "user_123",
            "role": "patient"
        }
    raise HTTPException(status_code=401, detail="Invalid credentials")

@router.post("/signup")
async def signup(request: SignupRequest):
    """
    User registration endpoint
    Creates new patient or doctor account
    """
    return {
        "message": "User registered successfully",
        "user_id": "new_user_123",
        "email": request.email,
        "role": request.role
    }

@router.post("/send-otp")
async def send_otp(request: OTPRequest):
    """
    Send OTP to email or phone
    Used for 2FA and password reset
    """
    return {
        "message": "OTP sent successfully",
        "delivery_method": "email",
        "masked_email": request.email[:3] + "****"
    }

@router.post("/verify-otp")
async def verify_otp(request: OTPVerifyRequest):
    """
    Verify OTP code
    Returns success if OTP is valid
    """
    # Mock OTP verification
    if request.otp == "123456":
        return {
            "message": "OTP verified",
            "verified": True,
            "session_token": "session_token_xyz"
        }
    raise HTTPException(status_code=400, detail="Invalid OTP")

@router.post("/refresh-token")
async def refresh_token(refresh_token: str):
    """
    Refresh JWT token
    """
    return {
        "access_token": "new_jwt_token_" + refresh_token,
        "token_type": "bearer"
    }

@router.post("/logout")
async def logout():
    """
    Logout user
    Invalidates current session
    """
    return {"message": "Logged out successfully"}
