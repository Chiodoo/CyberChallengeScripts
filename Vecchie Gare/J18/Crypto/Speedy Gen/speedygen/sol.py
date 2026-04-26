from Crypto.PublicKey import RSA
import math
from itertools import islice
import os


# Iterative version of the extended GCD algorithm. Thx Wikipedia :)
def egcd(b, a):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while a != 0:
        q, b, a = b // a, a, b % a
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return  b, x0, y0

# Computes the inverse of a modulo m.
def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m
    
# Create a directory ignoring errors if it already exists.
def mkdir(name):
    try:
        os.mkdir(name, 0o755)
    except FileExistsError:
        pass

# Save the specified key to file.
def save(key, fname):
    with open(fname, 'wb') as f:
        f.write(key.exportKey())
    
mkdir('privkeys')

with open("users.txt") as f:
    users = [line.strip() for line in f if line.strip()]


# Mi calcolo come prima cosa il fattore condiviso p
with open(f"pubkeys/{users[0]}.pem") as f:
    key1 = RSA.import_key(f.read())
    
with open(f"pubkeys/{users[1]}.pem") as f:
    key2 = RSA.import_key(f.read())

p = math.gcd(key1.n, key2.n)

for user in users:
    
    with open(f"pubkeys/{user}.pem") as f:
        pubkey = RSA.import_key(f.read())
    
    n = pubkey.n
    e = pubkey.e

    q = pubkey.n // p
    phin = (p-1)*(q-1)
    d = modinv(e, phin)
    key = RSA.construct((pubkey.n, e, d))

    save(key, 'privkeys/{}.pem'.format(user.strip()))