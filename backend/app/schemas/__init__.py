"""
Schemas package - Schémas Pydantic pour validation et sérialisation
"""

from .user_schemas import (
    UserCreate, 
    UserResponse, 
    UserLogin, 
    UserUpdate, 
    AuthResponse
)
from .product_schemas import (
    ProductCreate, 
    ProductResponse, 
    ProductUpdate, 
    ProductListResponse
)
from .order_schemas import (
    OrderCreate, 
    OrderResponse, 
    OrderUpdate, 
    OrderSummary,
    OrderItemSchema, 
    ShippingAddressSchema
)
from .category_schemas import (
    CategoryCreate, 
    CategoryResponse, 
    CategoryUpdate,
    CategoryWithCountResponse
)
from .common_schemas import (
    PaginatedResponse,
    ErrorResponse,
    MessageResponse,
    TokenResponse
)

__all__ = [
    # User schemas
    'UserCreate',
    'UserResponse',
    'UserLogin',
    'UserUpdate',
    'AuthResponse',
    
    # Product schemas
    'ProductCreate',
    'ProductResponse',
    'ProductUpdate',
    'ProductListResponse',
    
    # Order schemas
    'OrderCreate',
    'OrderResponse',
    'OrderUpdate',
    'OrderSummary',
    'OrderItemSchema',
    'ShippingAddressSchema',
    
    # Category schemas
    'CategoryCreate',
    'CategoryResponse',
    'CategoryUpdate',
    'CategoryWithCountResponse',
    
    # Common schemas
    'PaginatedResponse',
    'ErrorResponse',
    'MessageResponse',
    'TokenResponse'
]