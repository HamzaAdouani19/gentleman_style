from pydantic import BaseModel, Field
from typing import Optional

# ✅ Base Category Schema
class CategoryBase(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str] = Field(None, max_length=500)

# ✅ Create Schema
class CategoryCreate(CategoryBase):
    pass

# ✅ Update Schema
class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None, max_length=500)

# ✅ Response Schema
class CategoryResponse(CategoryBase):
    id: str

    class Config:
        from_attributes = True

# ✅ Category with products count
class CategoryWithCountResponse(CategoryResponse):
    products_count: int