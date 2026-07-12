import requests

# Il numero da matchare dovrebbe essere 9999999999999999, ma usando un numero più grande dato che è salvato mantissa ed esponente allora si approssima a tutti 9
n = 10000000000000000
r = requests.get(f"http://numbersgobrrr.challs.speedrun.cyberchallenge.it:3000/?n={n}")
print(r.text)