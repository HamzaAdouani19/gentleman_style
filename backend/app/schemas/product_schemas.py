from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# ✅ Base Product Schema
class ProductBase(BaseModel):
    name: str = Field(..., max_length=100, example="iPhone 14")
    description: str = Field(..., example="Latest Apple iPhone 14 with A16 Bionic chip")
    price: float = Field(..., gt=0, example=999.99)
    brand: str = Field(..., example="Apple")
    category: str = Field(..., example="Smartphones")
    quantity: int = Field(..., ge=0, example=50)

# ✅ Request Schema (Create Product)
class ProductCreate(ProductBase):
    countInStock: Optional[int] = Field(0, ge=0)
    isFeatured: Optional[bool] = False

# ✅ Request Schema (Update Product)
class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    brand: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[int] = Field(None, ge=0)
    countInStock: Optional[int] = Field(None, ge=0)
    isFeatured: Optional[bool] = None

# ✅ Response Schema (Frontend output)
class ProductResponse(ProductBase):
    id: str
    countInStock: int
    rating: float
    numReviews: int
    isFeatured: bool
    createdAt: datetime

    class Config:
        from_attributes = True

# ✅ Product list response with pagination
class ProductListResponse(BaseModel):
    products: list[ProductResponse]
    page: int
    pages: int
    total: int