from fastapi import APIRouter , Request
from schemas.user import UserCreate, UserOut
from controllers.user_controller import *

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register")
async def create_user(request: Request):
    user = await request.json()  
    return await create_user_service(user)

@router.get("/login")
async def login_user(request: Request):
    user = await request.json()  
    return await login_service(user["email"], user["password"])
