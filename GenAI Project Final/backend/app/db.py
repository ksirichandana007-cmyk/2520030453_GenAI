from pymongo import MongoClient
from .config import env
client = MongoClient(env("MONGO_URL","mongodb://localhost:27017"), serverSelectionTimeoutMS=2000)
def chats(): return client["helpdesk"]["chats"]
def users(): return client["helpdesk"]["users"]
