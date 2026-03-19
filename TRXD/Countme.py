from pwn import *
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def xor(a,b):
    return bytes([(aa ^ bb) for aa, bb in zip(a, b)])

# r = remote("cyberchallenge.diag.uniroma1.it", 5007)

# r.interactive()

flag_ct = bytes.fromhex("01220862fae9a87f38d7a2d7250e972f8a177049ae8d0b7d3c231203c8") #Mi ricavo i byte della chiave

pt1 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa".encode() # Trasformo il plain text (che ho scelto) in byte

# Mi prendo i byte del testo cifrato dalla stringa in plaintext che conosco
cp1 = bytes.fromhex("03200077e0fbfd736ae9ad862a0cc51198427c1b909c182c3f2e400fd4e7cf1205b3e41f028068505e14e376ece42861f12e5906745fac22a215cb2dbcbd")

# Faccio lo xor di plaintext e ciphertext per trovare la chiave
k = xor(pt1, cp1) 

# Faccio lo xor di chiave e flag cifrata per trovare la flag
flag = xor(flag_ct, k)

print(flag.decode())

