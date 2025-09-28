from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

# ✅ Request schema (signup)
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, example="hamza_dev")
    email: EmailStr = Field(..., example="hamza@example.com")
    password: str = Field(..., min_length=6, example="strongpassword")

# ✅ Request schema (login)
class UserLogin(BaseModel):
    email: EmailStr = Field(..., example="hamza@example.com")
    password: str = Field(..., min_length=6, example="strongpassword")

# ✅ Response schema (frontend)
class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    isAdmin: bool
    createdAt: datetime

    class Config:
        from_attributes = True

# ✅ User update schema
class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=6)

# ✅ Auth response schema
class AuthResponse(BaseModel):
    token: str
    user: UserResponse