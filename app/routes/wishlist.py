from fastapi import APIRouter
from app.services.wishlist_service import *

router = APIRouter()

@router.post("/add")
def add(user_id: str, product_id: str):
    return add_to_wishlist(user_id, product_id)

@router.get("/")
def get(user_id: str):
    return get_wishlist(user_id)

@router.delete("/remove")
def remove(user_id: str, product_id: str):
    return remove_from_wishlist(user_id, product_id)