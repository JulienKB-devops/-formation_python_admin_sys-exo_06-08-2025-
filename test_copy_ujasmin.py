import re
import psycopg2
import os
from dotenv import load_dotenv

# Chargement des variables d'environnement depuis le fichier .env
load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

# Connexion à la base PostgreSQL
try:
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    cursor = conn.cursor()
except Exception as e:
    print(f"Erreur de connexion à la base de données : {e}")
    exit(1)

# Fichier log à lire
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"
lignes_inserees = 0

try:
    with open(fichier_log, "r") as f:
        for ligne in f:
            match = re.search(r"id:([^\s]+).*?stat:([^\s]+)", ligne)
            if match:
                message_id = match.group(1).strip("[]")  # Nettoyage
                stat = match.group(2).strip("[]")

                try:
                    cursor.execute(
                        "INSERT INTO ujasmin (id, stat) VALUES (%s, %s)",
                        (message_id, stat)
                    )
                    lignes_inserees += 1
                except Exception as db_err:
                    print(f"Erreur lors de l'insertion : {db_err}")
except FileNotFoundError:
    print(f"Fichier non trouvé : {fichier_log}")
    exit(1)

# Validation et fermeture
conn.commit()
cursor.close()
conn.close()

print(f"{lignes_inserees} lignes insérées en base.")
