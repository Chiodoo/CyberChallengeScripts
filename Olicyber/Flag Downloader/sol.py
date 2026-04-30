import requests


headers = {'Accept': 'application/json'}
flag = ""
r = requests.get("http://flagdownloader.challs.olicyber.it/download/flag/0", headers=headers)

next = r.json()["n"]
flag += r.json()["c"]

while True:

    r = requests.get(f"http://flagdownloader.challs.olicyber.it/download/flag/{str(next)}", headers=headers)
    print(r.text)
    flag += r.json()["c"]
    next = r.json()["n"]
    print(flag)