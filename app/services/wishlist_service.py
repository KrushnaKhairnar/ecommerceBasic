from app.database import db
from bson import ObjectId

from locale import str
def add_to_wishlist(user_id, product_id):
    db.wishlist.update_one(
        {"user_id": user_id},
        {"$addToSet": {"products": ObjectId(product_id)}},
        upsert=True
    )
    return {"message": "Added to wishlist"}


# def get_wishlist(user_id):
#     data = db.wishlist.find_one({"user_id": user_id})
#     return {"products": data["products"] if data else []}

def get_wishlist(user_id):
    wishlist = db.wishlist.find_one({"user_id": user_id})

    if not wishlist:
        return {"products": []}

    return {
        "products": [str(p) for p in wishlist["products"]]
    }


def remove_from_wishlist(user_id, product_id):
    db.wishlist.update_one(
        {"user_id": user_id},
        {"$pull": {"products": ObjectId(product_id)}}
    )
    return {"message": "Removed"}