from beanie import Document
from pydantic import BaseModel, Field
from typing import Optional

class Category(Document):
    name: str = Field(..., max_length=255)
    description: Optional[str] = Field(None, max_length=500)
    
    class Settings:
        name = "categories"


# Schémas Pydantic
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class CategoryResponse(CategoryBase):
    id: str

    class Config:
        from_attributes = True