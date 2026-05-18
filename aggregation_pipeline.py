from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]
pipeline = [
    # Stage 1: $match — filtra (come find)
    {"$match": {"stato": "consegnato", "data_ordine": {'$gt': datetime(2025, 1, 1)}}},
    # Stage 2: $group — raggruppa e calcola
    {
        "$group": {
            "_id": "$citta",
            "totaleVendite": {"$sum": "$totale"},
            "numOrdini": {"$count": {}},
            "mediaOrdine": {"$avg": "$totale"},
        }
    },
    # Stage 3: $sort — ordina per totale decrescente
    {"$sort": {"totaleVendite": -1}},
    # Stage 4: $limit — solo le top 5 città
    {"$limit": 5},
    # Stage 5: $project — formatta l'output
    {"$project": {"citta": "$_id", "totaleVendite": 1, "numOrdini": 1, "_id": 0}},
]
risultati = list(db["ordini"].aggregate(pipeline))
for r in risultati:
    print(r)
