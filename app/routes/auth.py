from fastapi import APIRouter
from app.models.user import UserSignup, UserLogin
from app.services.auth_service import signup, signin

router = APIRouter()

@router.post("/signup")
def register(user: UserSignup):
    return signup(user)

@router.post("/login")
def login(user: UserLogin):
    return signin(user)