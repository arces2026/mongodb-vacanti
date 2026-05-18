from pymongo import MongoClient

# Connessione al server MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Creazione del database
mydb = client["geo_database"]

# Creazione delle collezioni
regioni = mydb["regioni"]
comuni = mydb["comuni"]
quartieri = mydb["quartieri"]
edifici = mydb["edifici"]

# Inserimento di dati di esempio
regioni_data = [
    {"_id": 1, "nome": "Lombardia"},
    {"_id": 2, "nome": "Lazio"},
    {"_id": 3, "nome": "Campania"},
    {"_id": 4, "nome": "Sicilia"}
]

comuni_data = [
    {"_id": 1, "nome": "Milano", "regione_id": 1},
    {"_id": 2, "nome": "Roma", "regione_id": 2},
    {"_id": 3, "nome": "Napoli", "regione_id": 3},
    {"_id": 4, "nome": "Palermo", "regione_id": 4},
    {"_id": 5, "nome": "Brescia", "regione_id": 1},
    {"_id": 6, "nome": "Varese", "regione_id": 1},
    {"_id": 7, "nome": "Frosinone", "regione_id": 2},
    {"_id": 8, "nome": "Caserta", "regione_id": 3},
    {"_id": 9, "nome": "Catania", "regione_id": 4},
    {"_id": 10, "nome": "Messina", "regione_id": 4}
]

quartieri_data = [
    {"_id": 1, "nome": "Centro", "comune_id": 1, "regione_id": 1},
    {"_id": 2, "nome": "Navigli", "comune_id": 1, "regione_id": 1},
    {"_id": 3, "nome": "Trastevere", "comune_id": 2, "regione_id": 2},
    {"_id": 4, "nome": "Vomero", "comune_id": 3, "regione_id": 3},
    {"_id": 5, "nome": "Mondello", "comune_id": 4, "regione_id": 4},
    {"_id": 6, "nome": "Centro Storico", "comune_id": 5, "regione_id": 1},
    {"_id": 7, "nome": "San Siro", "comune_id": 6, "regione_id": 1},
    {"_id": 8, "nome": "Centro", "comune_id": 7, "regione_id": 2},
    {"_id": 9, "nome": "San Leucio", "comune_id": 1, "regione_id": 3},
    {"_id": 10, "nome": "Acitrezza", "comune_id": 9, "regione_id": 4},
    {"_id": 11, "nome": "Masnago", "comune_id": 1, "regione_id": 1},
    {"_id": 12, "nome": "Biumo", "comune_id": 6, "regione_id": 1},
    {"_id": 13, "nome": "Sant'Eufemia", "comune_id": 5, "regione_id": 1},
    {"_id": 14, "nome": "Mompiano", "comune_id": 5, "regione_id": 1},
    {"_id": 15, "nome": "Chiaia", "comune_id": 3, "regione_id": 3},
    {"_id": 16, "nome": "Zisa", "comune_id": 4, "regione_id": 4},
    {"_id": 17, "nome": "San Giovanni", "comune_id": 2, "regione_id": 2},
    {"_id": 18, "nome": "Brera", "comune_id": 1, "regione_id": 1}
]

edifici_data = [
    {"_id": 1, "nome": "Duomo", "quartiere_id": 1},
    {"_id": 2, "nome": "Colosseo", "quartiere_id": 3},
    {"_id": 3, "nome": "Castel dell'Ovo", "quartiere_id": 4},
    {"_id": 4, "nome": "Teatro Massimo", "quartiere_id": 5},
    {"_id": 5, "nome": "Piazza della Loggia", "quartiere_id": 6},
    {"_id": 6, "nome": "Stadio San Siro", "quartiere_id": 7},
    {"_id": 7, "nome": "Abbazia di Montecassino", "quartiere_id": 8},
    {"_id": 8, "nome": "Reggia di Caserta", "quartiere_id": 9},
    {"_id": 9, "nome": "Cattedrale di Sant'Agata", "quartiere_id": 10},
    {"_id": 10, "nome": "Santuario di Montalto", "quartiere_id": 10}
]

# Inserimento nelle collezioni
regioni.insert_many(regioni_data)
comuni.insert_many(comuni_data)
quartieri.insert_many(quartieri_data)
edifici.insert_many(edifici_data)

print("Database creato e popolato con successo!")