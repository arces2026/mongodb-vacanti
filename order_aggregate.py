from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

cursor = db.orders.aggregate([
    {
        "$lookup": {
            "from": "crm.customers",
            "localField": "customer_id",
            "foreignField": "_id",
            "as": "customer"
        }
    }
])

for doc in cursor:
    print(doc)
