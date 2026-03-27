from fastapi import APIRouter
from app.models.cart import CartItem
from app.services.cart_service import add_to_cart
from locale import str
router = APIRouter()

@router.post("/add")
def add(user_id: str, item: CartItem):
    return add_to_cart(user_id, item.product_id, item.quantity)