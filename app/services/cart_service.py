from app.database import db
from bson import ObjectId


def add_to_cart(user_id, product_id, quantity):
    cart = db.cart.find_one({"user_id": user_id})

    item = {
        "product_id": ObjectId(product_id),
        "quantity": quantity
    }

    if not cart:
        db.cart.insert_one({"user_id": user_id, "items": [item]})
    else:
        db.cart.update_one(
            {"user_id": user_id},
            {"$push": {"items": item}}
        )

    return {"message": "Added to cart"}