from pymongo import MongoClient, ASCENDING, DESCENDING, TEXT
client = MongoClient("mongodb://localhost:27017")
db = client["myapp"]

# Indice singolo
db["utenti"].create_index([("email", ASCENDING)])
db["utenti"].create_index([("eta", DESCENDING)])

# Indice UNIQUE — email deve essere unica
db["utenti"].create_index([("email", ASCENDING)], unique=True)

# Indice composto — più campi insieme
db["utenti"].create_index([
 ("citta", ASCENDING),
 ("eta", DESCENDING)
]) # Ottimizza: find({citta:"Roma"}).sort("eta",-1)

# Indice su campo annidato
db["utenti"].create_index([("indirizzo.cap", ASCENDING)])

# Indice full-text
db["prodotti"].create_index([("nome", TEXT), ("desc", TEXT)])
db["prodotti"].find({ "$text": { "$search": "mongodb" } })

# Vedere gli indici
print(db["utenti"].index_information())

# explain() — verifica se usa l'indice
db["utenti"].find({ "email":"g@ecubing.it" }).explain()

# Eliminare un indice
db["utenti"].drop_index([("email", ASCENDING)])