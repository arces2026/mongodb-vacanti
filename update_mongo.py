from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

# update_one — aggiorna il PRIMO che matcha
db["utenti"].update_one(
 { "email": "g@ecubing.it" }, # FILTRO
 { "$set": { "eta": 41, "citta": "Roma" } }# MODIFICA
)

# update_many — aggiorna TUTTI quelli che matchano
db["utenti"].update_many({ "citta":"Milano" }, { "$set":{ "nazione":"IT" } })
print('hello world')
# Operatori (stessa sintassi, ma stringhe Python)
# $set   → imposta/aggiorna un campo
# $inc   → incrementa un numero
db["utenti"].update_one({"_id":"user_123"}, { "$inc": { "eta": 1 } })
# $push  → aggiunge elemento a un array
db["utenti"].update_one({"_id":"user_123"}, { "$push": { "ruoli":"mod" } })
# $pull  → rimuove elemento da un array
db["utenti"].update_one({"_id":"user_123"}, { "$pull": { "ruoli":"admin" } })
# $unset → rimuove un campo
db["utenti"].update_one({"_id":"user_123"}, { "$unset": { "vecchio":"" } })

# upsert — aggiorna O inserisce se non esiste
db["utenti"].update_one(
 { "email": "nuovo@mail.it" },
 { "$set": { "nome": "Mario" } },
 upsert=True # ← parametro Python!
)