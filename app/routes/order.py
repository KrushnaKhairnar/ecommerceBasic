from fastapi import APIRouter
from app.models.order import OrderCreate
from app.services.order_service import place_order

router = APIRouter()

@router.post("/")
def order(data: OrderCreate):
    return place_order(data.user_id, data.payment_method)