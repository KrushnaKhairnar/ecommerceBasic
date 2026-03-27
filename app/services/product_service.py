

from app.database import db
from fastapi import HTTPException
from bson import ObjectId

def create_item(product):
    db.products.insert_one(product.dict())
    return {"message": "Product created"}




def get_product_by_id(product_id: str):
    try:
        product = db.products.find_one({"_id": ObjectId(product_id)})
    except:
        raise HTTPException(status_code=400, detail="Invalid ID")

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product["_id"] = str(product["_id"])
    return product

def create_item(product):
    result = db.products.insert_one(product.dict())
    return {"id": str(result.inserted_id)}