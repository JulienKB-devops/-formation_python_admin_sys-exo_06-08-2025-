import re
import psycopg2
import os
from dotenv import load_dotenv

# Charger les variables d'environnement depuis .env
load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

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
    print(f"❌ Erreur de connexion à la base : {e}")
    exit(1)

# Vider la table avant insertion
try:
    cursor.execute("TRUNCATE TABLE letexto_02 RESTART IDENTITY;")
    conn.commit()
    print("🧹 Table letexto_02 vidée et séquence réinitialisée.")
except Exception as e:
    print(f"❌ Erreur lors du nettoyage de la table : {e}")
    conn.rollback()
    cursor.close()
    conn.close()
    exit(1)

fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/letexto/messages.log.2025-08-02"

lignes_inserees = 0

with open(fichier_log, "r") as f:
    for ligne in f:
        # Extraire queue-msgid
        match_queue = re.search(r"\[queue-msgid:([^\]]+)\]", ligne)
        queue_msgid = match_queue.group(1).strip() if match_queue else None

        # Extraire smpp-msgid:b'...'
        match_smpp = re.search(r"\[smpp-msgid:b'(.*?)'\]", ligne)
        smpp_msgid = match_smpp.group(1).strip() if match_smpp else None

        # Insérer seulement si les deux valeurs existent et ne sont pas vides
        if queue_msgid and smpp_msgid:
            try:
                cursor.execute(
                    "INSERT INTO letexto_02 (queue_msgid, smpp_msgid) VALUES (%s, %s)",
                    (queue_msgid, smpp_msgid)
                )
                lignes_inserees += 1
            except Exception as db_err:
                print(f"⚠️ Erreur d'insertion pour queue_msgid={queue_msgid} : {db_err}")
                conn.rollback()  # débloquer la transaction après une erreur

# Valider les insertions restantes
conn.commit()
cursor.close()
conn.close()

print(f"✅ {lignes_inserees} lignes insérées en base PostgreSQL.")
