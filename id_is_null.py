import re

# Fichier log à analyser
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

nb_invalides = 0
lignes_invalides = []

with open(fichier_log, "r") as f:
    for num_ligne, ligne in enumerate(f, start=1):
        match = re.search(r"id:([^\s]*)", ligne)
        if match:
            message_id = match.group(1).strip("[]")

            # Vérifier si id est vide
            if not message_id:
                nb_invalides += 1
                lignes_invalides.append((num_ligne, message_id))
        else:
            # Ligne sans id du tout
            nb_invalides += 1
            lignes_invalides.append((num_ligne, None))

# Résultat
if nb_invalides > 0:
    print(f"⚠️ {nb_invalides} lignes ont un 'id' vide ou manquant :")
    for num, mid in lignes_invalides:
        print(f"Ligne {num} → id: {mid}")
else:
    print("✅ Tous les 'id' sont remplis.")
