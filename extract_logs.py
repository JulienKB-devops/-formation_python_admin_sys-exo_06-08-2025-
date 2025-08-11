import re

# Remplace par le nom réel de ton fichier
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/ujasmin/dlr.log.2025-08-02"

# Compteur
ligne_lue = 0
max_lignes = 490617

with open(fichier_log, "r") as f:
    for ligne in f:
        if ligne_lue >= max_lignes:
            break  # Arrêter après 100 lignes

        match = re.search(r"id:([^\s]+).*?stat:([^\s]+)", ligne)
        if match:
            id_value = match.group(1)
            stat_value = match.group(2)
            print(f"Ligne {ligne_lue + 1}: ID={id_value} | STAT={stat_value}")
        else:
            print(f"Ligne {ligne_lue + 1}: Champs non trouvés")

        ligne_lue += 1

with open(fichier_log, "r") as f:
    nombre_de_lignes = sum(1 for _ in f)

print(f"Nombre total de lignes : {nombre_de_lignes}")