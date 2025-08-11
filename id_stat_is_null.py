import re

# Fichier log à analyser
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

nb_invalides = 0
lignes_invalides = []

with open(fichier_log, "r") as f:
    for num_ligne, ligne in enumerate(f, start=1):
        match = re.search(r"id:([^\s]*)\s+.*?stat:([^\s]*)", ligne)
        if match:
            message_id = match.group(1).strip("[]")
            stat = match.group(2).strip("[]")

            # Vérifier si id ou stat est vide
            if not message_id or not stat:
                nb_invalides += 1
                lignes_invalides.append((num_ligne, message_id, stat))
        else:
            # Cas où la ligne ne contient pas id et stat
            nb_invalides += 1
            lignes_invalides.append((num_ligne, None, None))

# Résultat
if nb_invalides > 0:
    print(f"⚠️ {nb_invalides} lignes ont un 'id' ou 'stat' vide/manquant :")
    for num, mid, st in lignes_invalides:
        print(f"Ligne {num} → id: {mid} | stat: {st}")
else:
    print("✅ Tous les 'id' et 'stat' sont remplis.")
