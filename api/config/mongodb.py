from pymongo import MongoClient
import os

MONGODB_URI = os.getenv("MONGODB_URI")

if not MONGODB_URI:
    raise Exception("Missing MONGODB_URI")

client = logs_db = MongoClient(MONGODB_URI)
logs_db         = client["faceguard"]
logs_collection = logs_db["logs"]