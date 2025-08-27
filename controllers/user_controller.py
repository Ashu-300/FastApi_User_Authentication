from fastapi import HTTPException
from bson import ObjectId
from pydantic import EmailStr

from db.database import db
from models.user import user_helper
from schemas.user import UserCreate
from passlib.context import CryptContext
from jose import JWTError, jwt
import os

async def create_user_service(user:UserCreate):
    """Service to create a new user."""
    print(user)
    user = user.model_dump()
    if await db.users.find_one({"email": user["email"]}):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # user_dict = user.model_dump()
    # user_dict = user_helper(user)
   
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    user["password"] = pwd_context.hash(user["password"])
    result = await db.users.insert_one(user)
    new_user = await db.users.find_one({"_id": result.inserted_id})
    print(new_user)
    return {
        "message": "User created successfully",
        "id": str(new_user["_id"]),  
        "name": new_user["name"],
        "email": new_user["email"]
    }

async def login_service(user_email: str , user_password: str ):
    secretKey = os.getenv("SECRET_KEY")
    ALGORITHM = "HS256"
    try:
        user = await db.users.find_one({"email": user_email})
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        if not pwd_context.verify(user_password, user["password"]):
            raise HTTPException(status_code=400, detail="Incorrect password")
        
        token_data = {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"]
        }
        token = jwt.encode(token_data, secretKey, algorithm=ALGORITHM)
        return {"message":"user logedIn successfully",
                "_id":str(user["_id"]) ,
                "name":user["name"] ,
                "access_token": token,
                "token_type": "bearer"}
    except JWTError:
        raise HTTPException(status_code=403, detail="Could not validate credentials")

   