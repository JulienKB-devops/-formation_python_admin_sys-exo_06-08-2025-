#!/usr/bin/env python3

import re

# Définition du pattern réduit pour extraire seulement queue-msgid et smpp-msgid
pattern = re.compile(
    r"\[queue-msgid:(?P<queue_msgid>[^\]]+)]\s+"
    r"\[smpp-msgid:b'(?P<smpp_msgid>[^\']+)']"
)

# Fichier de log à lire
fichier_path = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/letexto/messages.log.2025-08-02"

# Nombre maximum de lignes à afficher
max_lignes = 100
compteur = 0

# En-tête
print(f"{'N°':<4} {'queue-msgid':<30} {'smpp-msgid':<30}")

with open(fichier_path, "r") as fichier:
    for ligne in fichier:
        if compteur >= max_lignes:
            break
        ligne = ligne.strip()
        match = pattern.search(ligne)
        if match:
            data = match.groupdict()
            compteur += 1
            print(f"{compteur:<4} {data['queue_msgid']:<30} {data['smpp_msgid']:<30}")

