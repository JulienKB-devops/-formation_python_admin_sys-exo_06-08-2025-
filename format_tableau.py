#!/usr/bin/env python3

import re

# Définition de l'expression régulière
pattern = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>\w+)\s+"
    r"(?P<pid>\d+)\s+"
    r"(?P<type>SMS-\w+)\s+"
    r"\[cid:(?P<cid>[^\]]+)]\s+"
    r"\[queue-msgid:(?P<queue_msgid>[^\]]+)]\s+"
    r"\[smpp-msgid:b'(?P<smpp_msgid>[^\']+)']\s+"
    r"\[status:(?P<status>[^\]]+)]\s+"
    r"\[prio:(?P<prio>\d+)]\s+"
    r"\[dlr:(?P<dlr>[^\]]+)]\s+"
    r"\[validity:(?P<validity>[^\]]+)]\s+"
    r"\[from:b'(?P<sender>[^\']+)']\s+"
    r"\[to:b'(?P<receiver>[^\']+)']\s+"
    r"\[content:\*\* (?P<content_size>\d+) byte content \*\*]"
)

# Fichier à lire
fichier_path = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/websms/opportun.log.2025-08-02"

# Nombre de lignes à afficher
max_lignes = 100
compteur = 0

print(f"{'N°':<4} {'Timestamp':<20} {'Queue-ID':<25} {'Status':<25} {'Sender':<15} {'Receiver':<15}")

with open(fichier_path, "r") as fichier:
    for ligne in fichier:
        if compteur >= max_lignes:
            break
        ligne = ligne.strip()
        match = pattern.search(ligne)
        if match:
            data = match.groupdict()
            compteur += 1
            print(f"{compteur:<4} {data['timestamp']:<20} {data['queue_msgid']:<25} {data['status']:<25} {data['sender']:<15} {data['receiver']:<15}")

