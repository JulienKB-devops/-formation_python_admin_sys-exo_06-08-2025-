import re

# Fichier log à lire
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

resultats = []

with open(fichier_log, "r") as f:
    for num_ligne, ligne in enumerate(f, start=1):
        # Cherche uniquement dans la partie [content:b'...']
        match_content = re.search(r"\[content:b'(.*?)'\]", ligne)
        if match_content:
            contenu = match_content.group(1)  # Ce qu'il y a entre les quotes

            # Extraire id et stat depuis ce contenu
            match_id_stat = re.search(r"id:([^\s]+).*?stat:([^\s]+)", contenu)
            if match_id_stat:
                message_id = match_id_stat.group(1).strip("[]")
                stat = match_id_stat.group(2).strip("[]")
                resultats.append((num_ligne, message_id, stat))

# Affichage des résultats
if resultats:
    for num, mid, st in resultats:
        print(f"Ligne {num} → id: {mid} | stat: {st}")
else:
    print("⚠️ Aucun couple id/stat trouvé.")
