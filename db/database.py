from motor.motor_asyncio import AsyncIOMotorClient
import os

client = AsyncIOMotorClient(os.getenv("DATABASE_URL"))
db = client["fastapi_db"]
