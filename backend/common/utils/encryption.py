import bcrypt
from cryptography.fernet import Fernet
from typing import Optional

class EncryptionUtils:
    def __init__(self):
        # For production, use environment variables
        self.cipher_key = b"your-cipher-key-256-bits-long-"  # Should be 32 bytes
        self.cipher = Fernet(self.cipher_key)

    def hash_password(self, password: str) -> str:
        """Hash password using bcrypt"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode(), salt).decode()

    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode(), hashed_password.encode())

    def encrypt_data(self, data: str) -> str:
        """Encrypt data using Fernet (AES-256)"""
        return self.cipher.encrypt(data.encode()).decode()

    def decrypt_data(self, encrypted_data: str) -> str:
        """Decrypt data using Fernet"""
        return self.cipher.decrypt(encrypted_data.encode()).decode()

encryption_utils = EncryptionUtils()
