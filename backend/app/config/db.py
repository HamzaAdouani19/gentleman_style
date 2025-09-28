import os
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.user_model import User
from app.models.product_model import Product
from app.models.order_model import Order
from app.models.category_model import Category

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "farm_ecommerce")
client = AsyncIOMotorClient(MONGO_URI)
db = client[DATABASE_NAME]

async def connect_to_mongo():
    await init_beanie(
        database=db,
        document_models=[User, Product, Order, Category]
    )
    print("✅ Connected to MongoDB")

async def close_mongo_connection():
    client.close()
    print("✅ Disconnected from MongoDB")
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
import os
from ..models.user_model import User
from ..models.product_model import Product
from ..models.order_model import Order
from ..models.category_model import Category

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "farm_ecommerce")

client = AsyncIOMotorClient(MONGO_URI)
db = client[DATABASE_NAME]

async def connect_to_mongo():
    await init_beanie(
        database=db,
        document_models=[User, Product, Order, Category]
    )
    print("Connected to MongoDB")

async def close_mongo_connection():
    client.close()
    print("Disconnected from MongoDB")
