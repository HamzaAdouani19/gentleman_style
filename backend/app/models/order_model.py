from beanie import Document
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# ✅ Embedded document for order items
class OrderItem(BaseModel):
    name: str
    qty: int = Field(..., ge=1)
    price: float = Field(..., ge=0)
    product: str  # Product ID

# ✅ Embedded document for shipping address
class ShippingAddress(BaseModel):
    address: str
    city: str
    postalCode: str
    country: str

# ✅ Main Order document
class Order(Document):
    user: str  # User ID
    orderItems: List[OrderItem]
    shippingAddress: ShippingAddress
    paymentMethod: str

    itemsPrice: float = Field(..., ge=0)
    shippingPrice: float = Field(..., ge=0)
    taxPrice: float = Field(..., ge=0)
    totalPrice: float = Field(..., ge=0)

    isPaid: bool = False
    paidAt: Optional[datetime] = None

    isDelivered: bool = False
    deliveredAt: Optional[datetime] = None

    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "orders"


# Schémas Pydantic
class OrderItemSchema(BaseModel):
    name: str
    qty: int = Field(..., ge=1)
    price: float = Field(..., ge=0)
    product: str

class ShippingAddressSchema(BaseModel):
    address: str
    city: str
    postalCode: str
    country: str

class OrderCreate(BaseModel):
    orderItems: List[OrderItemSchema]
    shippingAddress: ShippingAddressSchema
    paymentMethod: str

class OrderResponse(BaseModel):
    id: str
    user: str
    orderItems: List[OrderItemSchema]
    shippingAddress: ShippingAddressSchema
    paymentMethod: str

    itemsPrice: float
    shippingPrice: float
    taxPrice: float
    totalPrice: float

    isPaid: bool
    paidAt: Optional[datetime]
    isDelivered: bool
    deliveredAt: Optional[datetime]
    createdAt: datetime

    class Config:
        from_attributes = True