from pymongo import MongoClient
from datetime import datetime
client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

# delete_one — elimina il PRIMO che matcha
ris = db["utenti"].delete_one({ "email": "x@mail.it" })
print(ris.deleted_count) # 1

# delete_many — elimina TUTTI quelli che matchano
db["utenti"].delete_many({ "attivo": False })

# ATTENZIONE: delete_many con {} svuota tutto!
db["utenti"].delete_many({})

# drop() — elimina l'intera collection
db["utenti"].drop()

# find_one_and_delete — elimina E restituisce il doc
eliminato = db["utenti"].find_one_and_delete(
 { "email": "x@mail.it" }
)
print(eliminato) # il documento eliminato (dict Python)

# ── SOFT DELETE — preferibile in produzione ─────
from datetime import datetime
db["utenti"].update_one(
 { "_id": id },
 { "$set": {
"eliminato": True,
"eliminato_at": datetime.now()
}}
)
# Nelle query normali escludi gli eliminati:
db["utenti"].find({ "eliminato": { "$ne": True } })