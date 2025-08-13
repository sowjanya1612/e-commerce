from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
MONGO_URI = os.getenv('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client.get_database()

products = [
    {"title": "Aurora Headphones", "slug": "aurora-headphones", "price": 1999, "desc": "Comfortable wireless headphones with rich sound.", "image": ""},
    {"title": "Nebula Mug", "slug": "nebula-mug", "price": 499, "desc": "Color-changing mug with galaxy print.", "image": ""},
    {"title": "Starlight Tote", "slug": "starlight-tote", "price": 699, "desc": "Durable tote bag with neon stitching.", "image": ""}
]

coupons = [
    {"code": "WELCOME10", "discount_percent": 10, "active": True},
    {"code": "FESTIVE25", "discount_percent": 25, "active": True}
]

print('Seeding products and coupons...')

if db.products.count_documents({}) == 0:
    db.products.insert_many(products)
    print('Inserted products.')
else:
    print('Products already exist.')

if db.coupons.count_documents({}) == 0:
    db.coupons.insert_many(coupons)
    print('Inserted coupons.')
else:
    print('Coupons already exist.')

print('Done.')