import re

fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

ids_seen = set()
ids_duplicates = set()

with open(fichier_log, "r", encoding="utf-8", errors="ignore") as f:
    for ligne in f:
        match_content = re.search(r"\[content:b'(.*?)'\]", ligne)
        if match_content:
            contenu = match_content.group(1)
            match_id = re.search(r"id:([^\s]+)", contenu)
            if match_id:
                message_id = match_id.group(1)
                if message_id in ids_seen:
                    ids_duplicates.add(message_id)
                else:
                    ids_seen.add(message_id)

if ids_duplicates:
    print("🚨 ID en double trouvés :")
    for dup in ids_duplicates:
        print(dup)
else:
    print("✅ Aucun doublon trouvé.")
