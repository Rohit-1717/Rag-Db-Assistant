from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()  # 👈 THIS LINE IS CRITICAL

def get_db():
    mongo_uri = os.getenv("MONGO_URI")
    db_name = os.getenv("DB_NAME")

    if not mongo_uri or not db_name:
        raise ValueError("MONGO_URI or DB_NAME is not set in .env")

    client = MongoClient(mongo_uri)
    return client[db_name]

db = get_db()
workers_collection = db["workers"]
