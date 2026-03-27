from pydantic import BaseModel

class OrderCreate(BaseModel):
    user_id: str
    payment_method: str  # CASH / UPI