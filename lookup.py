from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

pipeline = [
    {
        "$lookup": {
            "from": "altro_database.customers",
            "localField": "customer_id",
            "foreignField": "_id",
            "as": "customer"
        }
    }
]

result = db.orders.aggregate(pipeline)
for doc in result:
    print(doc)
