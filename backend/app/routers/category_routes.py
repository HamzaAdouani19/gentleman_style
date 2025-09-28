from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from app.models.category_model import Category
from app.schemas.category_schemas import CategoryCreate, CategoryResponse, CategoryUpdate, CategoryWithCountResponse
from app.middlewares.auth import get_admin_user
from beanie import PydanticObjectId

router = APIRouter(prefix="/categories", tags=["Categories"])

# Create Category (Admin only)
@router.post("/", response_model=CategoryResponse, dependencies=[Depends(get_admin_user)])
async def create_category(category: CategoryCreate):
    # Check if category already exists
    existing_category = await Category.find_one(Category.name == category.name)
    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists"
        )
    
    new_category = Category(**category.dict())
    await new_category.insert()
    
    return CategoryResponse(
        id=str(new_category.id),
        name=new_category.name,
        description=new_category.description
    )

# Update Category (Admin only)
@router.put("/{category_id}", response_model=CategoryResponse, dependencies=[Depends(get_admin_user)])
async def update_category(category_id: PydanticObjectId, category: CategoryUpdate):
    existing_category = await Category.get(category_id)
    if not existing_category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    update_data = category.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(existing_category, field, value)
    
    await existing_category.save()
    
    return CategoryResponse(
        id=str(existing_category.id),
        name=existing_category.name,
        description=existing_category.description
    )

# Delete Category (Admin only)
@router.delete("/{category_id}", dependencies=[Depends(get_admin_user)])
async def delete_category(category_id: PydanticObjectId):
    category = await Category.get(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    await category.delete()
    return {"message": "Category deleted"}

# List Categories
@router.get("/", response_model=List[CategoryResponse])
async def list_categories():
    categories = await Category.find_all().to_list()
    return [
        CategoryResponse(
            id=str(category.id),
            name=category.name,
            description=category.description
        ) for category in categories
    ]

# Get Category by ID
@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(category_id: PydanticObjectId):
    category = await Category.get(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    return CategoryResponse(
        id=str(category.id),
        name=category.name,
        description=category.description
    )