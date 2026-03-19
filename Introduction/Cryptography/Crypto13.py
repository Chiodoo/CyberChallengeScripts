from pwn import *
from sage.all import *
from Crypto.Util.number import long_to_bytes, getPrime
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def rdp(nbits=1024):
     while True:
         p = random_prime(pow(2,nbits)-1, false, pow(2,(nbits-1)))
         if ZZ((p-1)/2).is_prime():
            return p
         
# Salve! Questo è il centralino D-H.
# Alice è in attesa di avere tue notizie! Purtroppo, questo canale di comunicazione non è sicuro.
# Per favore, scegli un "safe prime" da almeno 1024 bit. [Tale per cui (p-1)//2 sia a sua volta primo]
bigPrime = getPrime(1024)

r = remote("crypto-13.challs.olicyber.it",30006)

r.sendlineafter(b"p: ", str(bigPrime).encode())

generator = 2

r.sendlineafter(b"g: ", str(generator).encode())

PubKeyB = pow(generator,128,bigPrime)

r.recvuntil(b"Alice: Ciao! Mandami la tua chiave pubblica, per favore. ")
r.sendline(str(PubKeyB).encode())

r.recvuntil(b"Ecco la mia chiave pubblica. ")
PubKeyA_hex = r.recvline(False).decode().strip()
PubKeyA_int = int(PubKeyA_hex,16)

r.recvuntil(b"IV: ")
iv_hex = r.recvline(False).decode().strip()
iv_bytes = bytes.fromhex(iv_hex)

r.recvuntil(b"msg: ")
msg_hex = r.recvline(False).decode().strip()
msg_bytes = bytes.fromhex(msg_hex)

# Calcolo la Shared Key
SK = pow(PubKeyA_int, 128, bigPrime)

SK_byte = long_to_bytes(SK)

cipher = AES.new(SK_byte[:16], AES.MODE_CBC, iv_bytes)

pt_padded = cipher.decrypt(msg_bytes)
pt = unpad(pt_padded, 16).decode()

print(pt)
r.interactive()