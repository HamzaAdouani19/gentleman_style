"""
Routers package - Points de terminaison API FastAPI
"""

from .user_routes import router as user_router
from .product_routes import router as product_router
from .order_routes import router as order_router
from .category_routes import router as category_router
from .upload_routes import router as upload_router

__all__ = [
    'user_router',
    'product_router',
    'order_router',
    'category_router',
    'upload_router'
]