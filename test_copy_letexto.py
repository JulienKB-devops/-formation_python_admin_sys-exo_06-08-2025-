#!/usr/bin/env python3

import re
import psycopg2

# 🔍 Expression régulière pour queue-msgid et smpp-msgid
pattern = re.compile(
    r"\[queue-msgid:(?P<queue_msgid>[^\]]+)]\s+"
    r"\[smpp-msgid:b'(?P<smpp_msgid>[^\']+)']"
)

# 📁 Chemin vers le fichier log
#fichier_path = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/letexto/messages.log.2025-08-02"

# 🔗 Connexion PostgreSQL
conn = psycopg2.connect(
    dbname="aroli",
    user="ubuntu",
    password="rockyLINUX",
    host="192.168.1.241",
    port="5332"
)
cur = conn.cursor()

# 🧾 Lecture du fichier et insertion
with open(fichier_path, "r") as fichier:
    for ligne in fichier:
        ligne = ligne.strip()
        match = pattern.search(ligne)
        if match:
            data = match.groupdict()
            queue_msgid = data['queue_msgid']
            smpp_msgid = data['smpp_msgid']
                                                                                        
            # 📥 Insertion dans la base
            cur.execute("""
                INSERT INTO letexto (queue_msgid, smpp_msgid)
                VALUES (%s, %s)
            """, (queue_msgid, smpp_msgid))

# 💾 Commit et fermeture
conn.commit()
cur.close()
conn.close()
print("Insertion terminée avec succès.")

