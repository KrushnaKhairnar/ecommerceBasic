from app.database import db
from datetime import datetime


def place_order(user_id, payment_method):
    cart = db.cart.find_one({"user_id": user_id})

    if not cart:
        return {"error": "Cart empty"}

    total = 0
    items = []

    for item in cart["items"]:
        product = db.products.find_one({"_id": item["product_id"]})
        if not product:
            continue

        total += product["price"] * item["quantity"]

        items.append({
            "product_id": item["product_id"],
            "quantity": item["quantity"],
            "price": product["price"]
        })

    order = {
        "user_id": user_id,
        "items": items,
        "total": total,
        "payment_method": payment_method,
        "payment_status": "success" if payment_method == "CASH" else "pending",
        "status": "placed",
        "created_at": datetime.utcnow()
    }

    db.orders.insert_one(order)
    db.cart.delete_one({"user_id": user_id})

    return order