from beanie import Document
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class Product(Document):
    name: str = Field(..., max_length=100)
    description: str
    price: float = Field(..., ge=0)
    brand: str
    category: str
    quantity: int = Field(..., ge=0)
    countInStock: int = 0
    rating: float = 0
    numReviews: int = 0
    isFeatured: bool = False
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "products"


# Schémas Pydantic
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float = Field(..., gt=0)
    brand: str
    category: str
    quantity: int = Field(..., ge=0)
    countInStock: Optional[int] = 0
    isFeatured: Optional[bool] = False

class ProductResponse(BaseModel):
    id: str
    name: str
    description: str
    price: float
    brand: str
    category: str
    quantity: int
    countInStock: int
    rating: float
    numReviews: int
    isFeatured: bool
    createdAt: datetime

    class Config:
        from_attributes = True