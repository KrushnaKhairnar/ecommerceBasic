from app.database import db
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def signup(user):
    if db.users.find_one({"email": user.email}):
        return {"error": "User exists"}

    hashed = pwd_context.hash(user.password)

    db.users.insert_one({
        "name": user.name,
        "email": user.email,
        "password": hashed
    })

    return {"message": "Signup successful"}


def signin(user):
    db_user = db.users.find_one({"email": user.email})

    if not db_user or not pwd_context.verify(user.password, db_user["password"]):
        return {"error": "Invalid credentials"}
  
    return {"Login Successful - user_id": str(db_user["_id"])}