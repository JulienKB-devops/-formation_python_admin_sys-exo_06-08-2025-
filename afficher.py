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


with open("/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/letexto/messages.log.2025-08-02", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.strip()
        match = pattern.search(ligne)
        if match:
            data = match.groupdict()
            print(data) 
