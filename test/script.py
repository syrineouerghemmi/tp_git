import psycopg2
import datetime

# Connexion à la base PostgreSQL (le hostname "postgresdb" correspond au nom du service dans docker-compose)
conn = psycopg2.connect(
    host="postgresdb",
    database="testdb",
    user="user1",
    password="pass123"
)

cursor = conn.cursor()

# Création de la table si elle n'existe pas
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id SERIAL PRIMARY KEY,
    message TEXT,
    created_at TIMESTAMP
)
""")

# Insertion d'un log avec la date/heure actuelle
msg = "Exécution du script à " + str(datetime.datetime.now())
cursor.execute(
    "INSERT INTO logs (message, created_at) VALUES (%s, %s)",
    (msg, datetime.datetime.now())
)

conn.commit()

# Affichage du nombre total d'enregistrements
cursor.execute("SELECT COUNT(*) FROM logs")
count = cursor.fetchone()[0]
print("Nombre d’enregistrements dans la table logs :", count)

# Fermeture propre de la connexion
cursor.close()
conn.close()