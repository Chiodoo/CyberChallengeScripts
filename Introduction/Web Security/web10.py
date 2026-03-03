import requests

url= 'http://web-10.challs.olicyber.it/'

r = requests.options(url)

print(r.headers)

payload = {'username': 'admin', 'password': 'admin'}
r = requests.put(url)

print(r.headers)