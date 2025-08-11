import re

# Fichier log à analyser
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

nb_nulls = 0
lignes_nulls = []

with open(fichier_log, "r") as f:
    for num_ligne, ligne in enumerate(f, start=1):
        match = re.search(r"id:([^\s]+).*?stat:([^\s]*)", ligne)
        if match:
            message_id = match.group(1).strip("[]")
            stat = match.group(2).strip("[]")

            # Si stat est vide ou None
            if not stat:
                nb_nulls += 1
                lignes_nulls.append((num_ligne, message_id, stat))
        else:
            # Ligne sans stat
            nb_nulls += 1
            lignes_nulls.append((num_ligne, None, None))

# Résultat
if nb_nulls > 0:
    print(f"⚠️ {nb_nulls} lignes ont un 'stat' vide ou manquant :")
    for num, mid, st in lignes_nulls:
        print(f"Ligne {num} → id: {mid} | stat: {st}")
else:
    print("✅ Aucun 'stat' vide trouvé.")
