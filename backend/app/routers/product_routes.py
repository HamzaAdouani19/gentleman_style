from fastapi import APIRouter, HTTPException, Depends, Query, status
from typing import List, Optional
from app.models.product_model import Product
from app.schemas.product_schemas import ProductCreate, ProductResponse, ProductUpdate, ProductListResponse
from app.middlewares.auth import get_current_user, get_admin_user
from beanie import PydanticObjectId

router = APIRouter(prefix="/api/products", tags=["Products"])

# Add Product (Admin only)
@router.post("/", response_model=ProductResponse, dependencies=[Depends(get_admin_user)])
async def add_product(product: ProductCreate):
    product_data = product.dict()
    new_product = Product(**product_data)
    await new_product.insert()
    
    return ProductResponse(
        id=str(new_product.id),
        name=new_product.name,
        description=new_product.description,
        price=new_product.price,
        brand=new_product.brand,
        category=new_product.category,
        quantity=new_product.quantity,
        countInStock=new_product.countInStock,
        rating=new_product.rating,
        numReviews=new_product.numReviews,
        isFeatured=new_product.isFeatured,
        createdAt=new_product.createdAt
    )

# Update Product (Admin only)
@router.put("/{product_id}", response_model=ProductResponse, dependencies=[Depends(get_admin_user)])
async def update_product(product_id: PydanticObjectId, product: ProductUpdate):
    existing_product = await Product.get(product_id)
    if not existing_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    update_data = product.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(existing_product, field, value)
    
    await existing_product.save()
    
    return ProductResponse(
        id=str(existing_product.id),
        name=existing_product.name,
        description=existing_product.description,
        price=existing_product.price,
        brand=existing_product.brand,
        category=existing_product.category,
        quantity=existing_product.quantity,
        countInStock=existing_product.countInStock,
        rating=existing_product.rating,
        numReviews=existing_product.numReviews,
        isFeatured=existing_product.isFeatured,
        createdAt=existing_product.createdAt
    )

# Delete Product (Admin only)
@router.delete("/{product_id}", dependencies=[Depends(get_admin_user)])
async def delete_product(product_id: PydanticObjectId):
    product = await Product.get(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    await product.delete()
    return {"message": "Product deleted"}

# Fetch Products (pagination + search) - REMOVED DUPLICATE
@router.get("/", response_model=ProductListResponse)
async def get_products(
    keyword: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(6, ge=1, le=50)
):
    query = {}
    if keyword:
        query["name"] = {"$regex": keyword, "$options": "i"}
    
    total = await Product.find(query).count()
    products = await Product.find(query).skip((page-1)*page_size).limit(page_size).to_list()
    
    return ProductListResponse(
        products=[
            ProductResponse(
                id=str(product.id),
                name=product.name,
                description=product.description,
                price=product.price,
                brand=product.brand,
                category=product.category,
                quantity=product.quantity,
                countInStock=product.countInStock,
                rating=product.rating,
                numReviews=product.numReviews,
                isFeatured=product.isFeatured,
                createdAt=product.createdAt
            ) for product in products
        ],
        page=page,
        pages=(total + page_size - 1) // page_size,
        total=total
    )

# Fetch Top Rated Products
@router.get("/top", response_model=List[ProductResponse])
async def get_top_products(
    limit: int = Query(5, ge=1, le=20, description="Number of top products to return")
):
    products = await Product.find().sort("-rating").limit(limit).to_list()
    return [
        ProductResponse(
            id=str(product.id),
            name=product.name,
            description=product.description,
            price=product.price,
            brand=product.brand,
            category=product.category,
            quantity=product.quantity,
            countInStock=product.countInStock,
            rating=product.rating,
            numReviews=product.numReviews,
            isFeatured=product.isFeatured,
            createdAt=product.createdAt
        ) for product in products
    ]

# Fetch Single Product
@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: PydanticObjectId):
    product = await Product.get(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return ProductResponse(
        id=str(product.id),
        name=product.name,
        description=product.description,
        price=product.price,
        brand=product.brand,
        category=product.category,
        quantity=product.quantity,
        countInStock=product.countInStock,
        rating=product.rating,
        numReviews=product.numReviews,
        isFeatured=product.isFeatured,
        createdAt=product.createdAt
    )