from fastapi import APIRouter
from app.models.product import Product
from app.services.product_service import create_item, get_product_by_id
from locale import str

router = APIRouter()

@router.post("/")
def create(product: Product):
    return create_item(product)

@router.get("/products/product/{id}", response_model=Product)
def get_product(product_id: str):
    return get_product_by_id(product_id)

