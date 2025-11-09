from fastapi import APIRouter, HTTPException, Depends, status
from datetime import datetime, timedelta
from pydantic import BaseModel, EmailStr
from typing import Optional
import uuid

from ..utils.jwt_utils import create_access_token, verify_token
from ..utils.otp_utils import OTPManager
from ..utils.encryption_utils import hash_password, verify_password
from ..models.user import User
from ..db.database import SessionLocal

router = APIRouter()
otp_manager = OTPManager()

class LoginRequest(BaseModel):
    email: str
    password: str

class SignupRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str  # 'patient' or 'doctor'

class OTPRequest(BaseModel):
    email: str
    phone: Optional[str] = None

class OTPVerifyRequest(BaseModel):
    email: str
    otp: str

class TokenRefreshRequest(BaseModel):
    refresh_token: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: int
    user: dict

@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    """
    User login endpoint
    Returns JWT token and user info if credentials are valid
    """
    db = SessionLocal()
    try:
        # Query user by email
        user = db.query(User).filter(User.email == request.email).first()
        
        if not user or not verify_password(request.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Generate tokens
        access_token = create_access_token(
            data={
                "sub": user.user_id,
                "email": user.email,
                "role": user.role
            }
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "expires_in": 3600,
            "user": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        }
    finally:
        db.close()

@router.post("/signup", response_model=TokenResponse)
async def signup(request: SignupRequest):
    """
    User registration endpoint
    Creates new patient or doctor account
    """
    db = SessionLocal()
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == request.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Create new user
        user_id = str(uuid.uuid4())
        user = User(
            user_id=user_id,
            name=request.name,
            email=request.email,
            password_hash=hash_password(request.password),
            role=request.role,
            created_at=datetime.utcnow(),
            is_active=True
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        
        # Generate tokens
        access_token = create_access_token(
            data={
                "sub": user.user_id,
                "email": user.email,
                "role": user.role
            }
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "expires_in": 3600,
            "user": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

@router.post("/send-otp")
async def send_otp(request: OTPRequest):
    """
    Send OTP to email or phone for 2FA/password reset
    """
    try:
        otp_code = otp_manager.generate_otp()
        
        # Store OTP with expiration (10 minutes)
        otp_manager.store_otp(request.email, otp_code, expires_in=600)
        
        # In production, send via Twilio/SendGrid
        # For now, log it (in production use email service)
        print(f"OTP for {request.email}: {otp_code}")
        
        return {
            "status": "otp_sent",
            "delivery_method": "email",
            "masked_email": request.email[:3] + "****" + request.email[request.email.index('@'):],
            "expires_in_seconds": 600
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/verify-otp")
async def verify_otp(request: OTPVerifyRequest):
    """
    Verify OTP code
    Returns session token if valid
    """
    try:
        if otp_manager.verify_otp(request.email, request.otp):
            # OTP verified, generate session token
            session_token = otp_manager.generate_session_token(request.email)
            
            return {
                "status": "otp_verified",
                "verified": True,
                "session_token": session_token,
                "message": "OTP verified successfully"
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired OTP"
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/refresh-token", response_model=TokenResponse)
async def refresh_token(request: TokenRefreshRequest):
    """
    Refresh access token using refresh token
    """
    try:
        payload = verify_token(request.refresh_token)
        
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        
        user_id = payload.get("sub")
        
        # Generate new access token
        new_access_token = create_access_token(
            data={
                "sub": user_id,
                "email": payload.get("email"),
                "role": payload.get("role")
            }
        )
        
        return {
            "access_token": new_access_token,
            "token_type": "bearer",
            "expires_in": 3600,
            "user": {
                "user_id": user_id,
                "email": payload.get("email"),
                "role": payload.get("role")
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token refresh failed"
        )

@router.post("/logout")
async def logout(authorization: str):
    """
    Logout user - invalidate token
    In production, blacklist the token
    """
    return {
        "status": "success",
        "message": "Logged out successfully"
    }

@router.post("/validate-token")
async def validate_token(authorization: str):
    """
    Validate current token
    """
    try:
        token = authorization.replace("Bearer ", "")
        payload = verify_token(token)
        
        if payload:
            return {
                "valid": True,
                "user_id": payload.get("sub"),
                "email": payload.get("email"),
                "role": payload.get("role")
            }
    except:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

@router.post("/reset-password-request")
async def reset_password_request(email: str):
    """
    Request password reset - sends OTP
    """
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user:
            # Don't reveal if user exists
            return {"status": "email_sent", "message": "If email exists, password reset link sent"}
        
        # Generate and send OTP
        otp_code = otp_manager.generate_otp()
        otp_manager.store_otp(email, otp_code, expires_in=1800)  # 30 minutes
        
        return {"status": "otp_sent", "message": "Password reset OTP sent to email"}
    finally:
        db.close()

@router.post("/reset-password")
async def reset_password(email: str, otp: str, new_password: str):
    """
    Reset password using OTP
    """
    db = SessionLocal()
    try:
        # Verify OTP
        if not otp_manager.verify_otp(email, otp):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired OTP"
            )
        
        # Update password
        user = db.query(User).filter(User.email == email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        user.password_hash = hash_password(new_password)
        db.commit()
        
        return {"status": "success", "message": "Password reset successfully"}
    finally:
        db.close()
