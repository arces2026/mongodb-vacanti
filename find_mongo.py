from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

# find() — restituisce un Cursor (iterabile)
tutti = list(db["utenti"].find({}))
uno = db["utenti"].find_one({}) # solo il primo
for item in tutti:
    print('Utente',item)
# Filtri semplici
palermitani = db["utenti"].find({ "citta": "Palermo" })
for palermitano in palermitani:
    print('palermitano', palermitano)
db["utenti"].find({ "eta": { "$gte": 30 } }) # eta >= 30
db["utenti"].find({ "eta": { "$gte": 18, "$lt": 35 } }) # 18-35

# Operatori
db["utenti"].find({ "citta": { "$in": ["Palermo","Roma"] } })
db["utenti"].find({ "$or": [{ "citta":"Palermo" },{ "citta":"Roma" }] })
import re
db["utenti"].find({ "nome": re.compile("^G", re.I) }) # regex

# Proiezione — scegli i campi
db["utenti"].find({}, { "nome":1, "email":1, "_id":0 })

# Sort + Limit + Skip (paginazione)
db["utenti"].find({}).sort("eta",-1).limit(10).skip(20)

# Campo annidato — dot notation
db["utenti"].find({ "indirizzo.citta": "Palermo" })