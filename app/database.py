from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/ecommmmmm")
db = client["ecommerce"]