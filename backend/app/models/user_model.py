from beanie import Document
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
import bcrypt

class User(Document):
    username: str = Field(..., max_length=50)
    email: EmailStr = Field(..., max_length=100)
    password_hash: str
    isAdmin: bool = False
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "users"

    # ✅ Set password (hash)
    def set_password(self, password: str):
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    # ✅ Verify password
    def check_password(self, password: str) -> bool:
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))


# Schémas Pydantic
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    isAdmin: bool
    createdAt: datetime

    class Config:
        from_attributes = True