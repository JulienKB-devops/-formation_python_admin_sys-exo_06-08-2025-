import re

#fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/letexto/messages.log.2025-08-02"
fichier_log = "/home/ubuntu/formation_python_admin_sys/exo_06-08-2025/websms/opportun.log.2025-08-02"


with open(fichier_log, "r") as f:
    for ligne in f:
        # Extraire queue-msgid
        match_queue = re.search(r"\[queue-msgid:([^\]]+)\]", ligne)
        queue_msgid = match_queue.group(1).strip() if match_queue else None

        # Extraire smpp-msgid:b'...'
        match_smpp = re.search(r"\[smpp-msgid:b'(.*?)'\]", ligne)
        smpp_msgid = match_smpp.group(1).strip() if match_smpp else None

        # Vérifier qu'ils ne sont pas vides ou None
        if queue_msgid and smpp_msgid:
            print(f"queue-msgid: {queue_msgid} | smpp-msgid: {smpp_msgid}")
        else:
            if not queue_msgid:
                print("queue-msgid manquant ou vide dans la ligne :")
                print(ligne.strip())
            if not smpp_msgid:
                print("smpp-msgid manquant ou vide dans la ligne :")
                print(ligne.strip())
