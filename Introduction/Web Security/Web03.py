import requests

r=requests.get("http://web-03.challs.olicyber.it/flag", headers={"X-Password":"admin"})

print(r.text)