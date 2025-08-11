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
    cursor.execute("TRUNCATE TABLE ujasmin_02 RESTART IDENTITY;")
    conn.commit()
    print("🧹 Table ujasmin_02 vidée et séquence réinitialisée.")
except Exception as e:
    print(f"❌ Erreur lors du nettoyage de la table : {e}")
    conn.rollback()
    cursor.close()
    conn.close()
    exit(1)

#fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

lignes_inserees = 0

with open(fichier_log, "r") as f:
    for ligne in f:
        match_content = re.search(r"\[content:b'(.*?)'\]", ligne)
        if match_content:
            contenu = match_content.group(1)
            match_id_stat = re.search(r"id:([^\s]+).*?stat:([^\s]+)", contenu)
            if match_id_stat:
                message_id = match_id_stat.group(1).strip("[]")
                stat = match_id_stat.group(2).strip("[]")

                if message_id and stat:
                    try:
                        cursor.execute(
                            "INSERT INTO ujasmin_02 (id, stat) VALUES (%s, %s)",
                            (message_id, stat)
                        )
                        lignes_inserees += 1
                    except Exception as db_err:
                        print(f"⚠️ Erreur d'insertion pour id={message_id} : {db_err}")
                        conn.rollback()  # débloquer la transaction après une erreur
                        # puis on peut continuer à insérer les autres lignes

# Valider les insertions restantes
conn.commit()
cursor.close()
conn.close()

print(f"✅ {lignes_inserees} lignes insérées en base PostgreSQL.")
