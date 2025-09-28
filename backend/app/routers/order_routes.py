from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from app.models.order_model import Order, OrderItem, ShippingAddress
from app.schemas.order_schemas import OrderCreate, OrderResponse, OrderSummary, OrderUpdate
from app.models.product_model import Product
from app.middlewares.auth import get_current_user
from beanie import PydanticObjectId
from datetime import datetime

router = APIRouter(prefix="/orders", tags=["Orders"])

# Utility Function
def calc_prices(order_items: List[OrderItem]):
    items_price = sum(item.price * item.qty for item in order_items)
    shipping_price = 0 if items_price > 100 else 10
    tax_rate = 0.15
    tax_price = round(items_price * tax_rate, 2)
    total_price = round(items_price + shipping_price + tax_price, 2)

    return {
        "itemsPrice": round(items_price, 2),
        "shippingPrice": round(shipping_price, 2),
        "taxPrice": tax_price,
        "totalPrice": total_price,
    }

# Create Order
@router.post("/", response_model=OrderResponse)
async def create_order(order: OrderCreate, current_user=Depends(get_current_user)):
    if not order.orderItems:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No order items"
        )
    
    # Verify products exist and get prices
    order_items = []
    for item in order.orderItems:
        product = await Product.get(item.product)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product not found: {item.product}"
            )
        
        order_items.append(OrderItem(
            name=item.name,
            qty=item.qty,
            price=product.price,
            product=item.product
        ))
    
    prices = calc_prices(order_items)
    
    # Create order
    new_order = Order(
        user=str(current_user.id),
        orderItems=order_items,
        shippingAddress=ShippingAddress(**order.shippingAddress.dict()),
        paymentMethod=order.paymentMethod,
        itemsPrice=prices["itemsPrice"],
        shippingPrice=prices["shippingPrice"],
        taxPrice=prices["taxPrice"],
        totalPrice=prices["totalPrice"]
    )
    
    await new_order.insert()
    
    return OrderResponse(
        id=str(new_order.id),
        user=new_order.user,
        orderItems=new_order.orderItems,
        shippingAddress=new_order.shippingAddress,
        paymentMethod=new_order.paymentMethod,
        itemsPrice=new_order.itemsPrice,
        shippingPrice=new_order.shippingPrice,
        taxPrice=new_order.taxPrice,
        totalPrice=new_order.totalPrice,
        isPaid=new_order.isPaid,
        paidAt=new_order.paidAt,
        isDelivered=new_order.isDelivered,
        deliveredAt=new_order.deliveredAt,
        createdAt=new_order.createdAt
    )

# Get All Orders (Admin only)
@router.get("/", response_model=List[OrderSummary])
async def get_all_orders(current_user=Depends(get_current_user)):
    if not current_user.isAdmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    
    orders = await Order.find_all().to_list()
    return [
        OrderSummary(
            id=str(order.id),
            user=order.user,
            totalPrice=order.totalPrice,
            isPaid=order.isPaid,
            isDelivered=order.isDelivered,
            createdAt=order.createdAt
        ) for order in orders
    ]

# Get User Orders
@router.get("/my-orders", response_model=List[OrderSummary])
async def get_user_orders(current_user=Depends(get_current_user)):
    orders = await Order.find(Order.user == str(current_user.id)).to_list()
    return [
        OrderSummary(
            id=str(order.id),
            user=order.user,
            totalPrice=order.totalPrice,
            isPaid=order.isPaid,
            isDelivered=order.isDelivered,
            createdAt=order.createdAt
        ) for order in orders
    ]

# Get Order by ID
@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(order_id: PydanticObjectId, current_user=Depends(get_current_user)):
    order = await Order.get(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # Check if user owns the order or is admin
    if order.user != str(current_user.id) and not current_user.isAdmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this order"
        )
    
    return OrderResponse(
        id=str(order.id),
        user=order.user,
        orderItems=order.orderItems,
        shippingAddress=order.shippingAddress,
        paymentMethod=order.paymentMethod,
        itemsPrice=order.itemsPrice,
        shippingPrice=order.shippingPrice,
        taxPrice=order.taxPrice,
        totalPrice=order.totalPrice,
        isPaid=order.isPaid,
        paidAt=order.paidAt,
        isDelivered=order.isDelivered,
        deliveredAt=order.deliveredAt,
        createdAt=order.createdAt
    )

# Mark Order as Paid
@router.put("/{order_id}/pay", response_model=OrderResponse)
async def mark_order_as_paid(
    order_id: PydanticObjectId, 
    payment_data: dict, 
    current_user=Depends(get_current_user)
):
    order = await Order.get(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # Check if user owns the order or is admin
    if order.user != str(current_user.id) and not current_user.isAdmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this order"
        )
    
    order.isPaid = True
    order.paidAt = datetime.utcnow()
    order.paymentResult = payment_data
    
    await order.save()
    
    return OrderResponse(
        id=str(order.id),
        user=order.user,
        orderItems=order.orderItems,
        shippingAddress=order.shippingAddress,
        paymentMethod=order.paymentMethod,
        itemsPrice=order.itemsPrice,
        shippingPrice=order.shippingPrice,
        taxPrice=order.taxPrice,
        totalPrice=order.totalPrice,
        isPaid=order.isPaid,
        paidAt=order.paidAt,
        isDelivered=order.isDelivered,
        deliveredAt=order.deliveredAt,
        createdAt=order.createdAt
    )

# Mark Order as Delivered (Admin only)
@router.put("/{order_id}/deliver", response_model=OrderResponse, dependencies=[Depends(get_current_user)])
async def mark_order_as_delivered(order_id: PydanticObjectId, current_user=Depends(get_current_user)):
    if not current_user.isAdmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    
    order = await Order.get(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    order.isDelivered = True
    order.deliveredAt = datetime.utcnow()
    
    await order.save()
    
    return OrderResponse(
        id=str(order.id),
        user=order.user,
        orderItems=order.orderItems,
        shippingAddress=order.shippingAddress,
        paymentMethod=order.paymentMethod,
        itemsPrice=order.itemsPrice,
        shippingPrice=order.shippingPrice,
        taxPrice=order.taxPrice,
        totalPrice=order.totalPrice,
        isPaid=order.isPaid,
        paidAt=order.paidAt,
        isDelivered=order.isDelivered,
        deliveredAt=order.deliveredAt,
        createdAt=order.createdAt
    )