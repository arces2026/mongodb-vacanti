from pymongo import MongoClient

# Connessione
client = MongoClient("mongodb://localhost:27017")
db = client["myapp"] # sceglie il database

# insert_one — inserisce UN documento
risultato = db["utenti"].insert_one({
 "nome": "Giovanni Vacanti",
 "email": "g@ecubing.it",
 "eta": 40,
 "ruoli": ["admin", "insegnante"],
 "citta": "Palermo"
})
print(risultato.inserted_id)
# ObjectId('64a3f8b2c1d4e5f6a7b8c9d0')

# insert_many — inserisce MOLTI documenti
db["utenti"].insert_many([
 { "nome":"Marco", "email":"m@mail.it", "eta":25, "citta":"Roma" },
 { "nome":"Laura", "email":"l@mail.it", "eta":30, "citta":"Milano" },
 { "nome":"Luca", "email":"v@mail.it", "eta":22, "citta":"Napoli" },
])

# _id personalizzato (deve essere UNICO)
db["prodotti"].insert_one({
"_id": "SKU-001",
 "nome": "Corso MongoDB",
 "prezzo": 299.00
})