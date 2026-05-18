from pymongo import MongoClient 
client = MongoClient("mongodb://localhost:27017") 
db = client["geo_database"] 


pipeline = [
    #stage1: $match - filtra i documenti per comune_id = 1 (Milano)
    {"$match": {"comune_id": 1}},
    #stage2: $group - raggruppa i documenti per regione_id e conta il numero di quartieri per ogni regione
    {"$group": {"_id": "$regione_id", "num_quartieri": {"$sum": 1}}},
    #stage3: $sort - ordina i risultati in ordine decrescente in base al numero di quartieri
    {"$sort": {"num_quartieri": -1}},
    #stage4: $limit - limita i risultati ai primi 5 comuni con più quartieri
    {"$limit": 5},
    #stage5: $lookup - unisce i risultati con la collezione "comuni" per ottenere i nomi dei comuni
    {"$lookup": {
        "from": "comuni",  # Nome corretto della collezione
        "localField": "_id", # Campo locale da confrontare (comune_id)
        "foreignField": "_id", # Campo nella collezione "comuni" da confrontare (id del comune)
        "as": "comune"
    }},
    #stage6: $unwind - decomprime l'array "comune" per ottenere un singolo documento
    {"$unwind": "$comune"}
]
result = db["quartieri"].aggregate(pipeline)
for doc in result:
    print(doc)