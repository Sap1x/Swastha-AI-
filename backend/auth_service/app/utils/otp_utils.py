import random
import string
from datetime import datetime, timedelta
from typing import Optional, Dict
import uuid

class OTPManager:
    def __init__(self):
        # In production, use Redis for OTP storage
        self.otp_store: Dict = {}  # {email: {code, expires_at}}
        self.session_store: Dict = {}  # {email: {token, created_at}}

    def generate_otp(self, length: int = 6) -> str:
        """Generate random OTP code"""
        return ''.join(random.choices(string.digits, k=length))

    def store_otp(self, email: str, otp_code: str, expires_in: int = 600):
        """Store OTP with expiration time"""
        self.otp_store[email] = {
            "code": otp_code,
            "created_at": datetime.utcnow(),
            "expires_at": datetime.utcnow() + timedelta(seconds=expires_in)
        }

    def verify_otp(self, email: str, otp_code: str) -> bool:
        """Verify OTP code"""
        if email not in self.otp_store:
            return False
        
        stored = self.otp_store[email]
        
        # Check expiration
        if datetime.utcnow() > stored["expires_at"]:
            del self.otp_store[email]
            return False
        
        # Check code
        if stored["code"] != otp_code:
            return False
        
        # OTP verified, delete it
        del self.otp_store[email]
        return True

    def generate_session_token(self, email: str) -> str:
        """Generate session token after OTP verification"""
        token = str(uuid.uuid4())
        self.session_store[email] = {
            "token": token,
            "created_at": datetime.utcnow()
        }
        return token

    def verify_session_token(self, email: str, token: str) -> bool:
        """Verify session token"""
        if email not in self.session_store:
            return False
        
        stored = self.session_store[email]
        
        # Session valid for 24 hours
        if datetime.utcnow() - stored["created_at"] > timedelta(hours=24):
            del self.session_store[email]
            return False
        
        return stored["token"] == token
