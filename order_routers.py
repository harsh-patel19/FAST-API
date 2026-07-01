from fastapi import APIRouter, HTTPException
from database import Session,engine
from models import Order, User
from schemas import OrderModel

session = Session(bind=engine)

order_router = APIRouter(
    prefix="/orders",
    tags=['orders']
)

@order_router.post("/")
async def create_order(order: OrderModel):

    user = session.query(User).filter(User.id == order.user_id).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    new_order = Order(
        quantity=order.quantity,
        order_status=order.order_status,
        pizza_size=order.pizza_size,
        user_id=order.user_id
    )

    session.add(new_order)
    session.commit()
    session.refresh(new_order)

    return {
        "message": "Order created successfully",
        "order_id": new_order.id
    }



@order_router.get("/")
async def get_orders():

    orders = session.query(Order).all()

    return orders



@order_router.get("/{id}")
async def get_order(id: int):

    order = session.query(Order).filter(
        Order.id == id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order



@order_router.put("/{id}")
async def update_order(id: int, order: OrderModel):

    db_order = session.query(Order).filter(
        Order.id == id
    ).first()

    if db_order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    db_order.quantity = order.quantity
    db_order.order_status = order.order_status
    db_order.pizza_size = order.pizza_size

    session.commit()

    return {
        "message": "Order updated successfully"
    }



@order_router.delete("/{id}")
async def delete_order(id: int):

    order = session.query(Order).filter(
        Order.id == id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    session.delete(order)
    session.commit()

    return {
        "message": "Order deleted successfully"
    }