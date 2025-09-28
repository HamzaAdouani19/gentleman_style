from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# ✅ Order Item schema
class OrderItemSchema(BaseModel):
    name: str = Field(..., example="iPhone 14")
    qty: int = Field(..., ge=1, example=2)
    price: float = Field(..., ge=0, example=999.99)
    product: str = Field(..., description="Product ID")

# ✅ Shipping Address schema
class ShippingAddressSchema(BaseModel):
    address: str = Field(..., example="123 Main Street")
    city: str = Field(..., example="New York")
    postalCode: str = Field(..., example="10001")
    country: str = Field(..., example="USA")

# ✅ Create Order request schema
class OrderCreate(BaseModel):
    orderItems: List[OrderItemSchema]
    shippingAddress: ShippingAddressSchema
    paymentMethod: str = Field(..., example="PayPal")

# ✅ Update Order schema
class OrderUpdate(BaseModel):
    isPaid: Optional[bool] = None
    paidAt: Optional[datetime] = None
    isDelivered: Optional[bool] = None
    deliveredAt: Optional[datetime] = None

# ✅ Response schema
class OrderResponse(BaseModel):
    id: str
    user: str
    orderItems: List[OrderItemSchema]
    shippingAddress: ShippingAddressSchema
    paymentMethod: str

    itemsPrice: float = Field(..., ge=0)
    shippingPrice: float = Field(..., ge=0)
    taxPrice: float = Field(..., ge=0)
    totalPrice: float = Field(..., ge=0)

    isPaid: bool
    paidAt: Optional[datetime]
    isDelivered: bool
    deliveredAt: Optional[datetime]
    createdAt: datetime

    class Config:
        from_attributes = True

# ✅ Order summary for list responses
class OrderSummary(BaseModel):
    id: str
    user: str
    totalPrice: float
    isPaid: bool
    isDelivered: bool
    createdAt: datetime

    class Config:
        from_attributes = True