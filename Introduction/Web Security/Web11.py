import requests

url = 'http://web-11.challs.olicyber.it/login'
payload = {'username': 'admin', 'password': 'admin'}

s = requests.session()

csrf = s.post(url, json=payload).json()['csrf']

i=0
for _ in range(4):
    csrf = s.post(url, json=payload).json()['csrf']
    r = s.get("http://web-11.challs.olicyber.it/flag_piece", params={'csrf':csrf, 'index':i})
    i+=1
    print(r.text)
