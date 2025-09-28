from pydantic import BaseModel
from typing import Generic, TypeVar, List, Optional

T = TypeVar('T')

# ✅ Generic pagination response
class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int

# ✅ Error response schema
class ErrorResponse(BaseModel):
    detail: str

# ✅ Message response schema
class MessageResponse(BaseModel):
    message: str

# ✅ Token response schema
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"