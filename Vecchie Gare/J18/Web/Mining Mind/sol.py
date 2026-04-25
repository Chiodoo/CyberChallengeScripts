import requests

data={"longitude":"-158", "latitude":"-45"}

s = requests.session()

p = s.post("https://miningmind.challs.cyberchallenge.it/api/auth", json=data)

if str(200) in str(p):

    g = s.get("https://miningmind.challs.cyberchallenge.it/device")

    print(g.text)