from fastapi import FastAPI
from app.routes import auth, cart, wishlist, product, order

app = FastAPI()

app.include_router(auth.router, prefix="/auth")
app.include_router(product.router, prefix="/products")
app.include_router(cart.router, prefix="/cart")
app.include_router(wishlist.router, prefix="/wishlist")
app.include_router(order.router, prefix="/order")
