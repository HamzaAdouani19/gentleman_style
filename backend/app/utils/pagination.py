from typing import List, TypeVar, Generic
from pydantic import BaseModel, Field
from math import ceil

T = TypeVar('T')

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int
    has_next: bool
    has_prev: bool

def paginate(items: List[T], page: int, size: int, total: int) -> PaginatedResponse[T]:
    """
    Crée une réponse paginée
    """
    pages = ceil(total / size) if size > 0 else 1
    has_next = page < pages
    has_prev = page > 1
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        size=size,
        pages=pages,
        has_next=has_next,
        has_prev=has_prev
    )

def calculate_skip_limit(page: int, size: int) -> tuple[int, int]:
    """
    Calcule les valeurs skip et limit pour MongoDB
    """
    skip = (page - 1) * size
    limit = size
    return skip, limit