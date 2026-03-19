from pwn import *
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# xor = lambda a, b: bytes([(aa ^ bb) for aa, bb in zip(a, b)])

r = remote("cyberchallenge.diag.uniroma1.it", 5007)

r.sendlineafter(b"choice: ", "1") # Quando arriva la parola "choiche: " manda "1"

r.recvuntil(b"Encrypted Flag (as hex): ") # Vai avangti finchè non arrivi a "Encrypted Flag (as hex): "

ctHex = r.recvline(False).decode() # Leggo quello dopo il puntatore fino a dove si è fermato fino a fine riga

ct = bytes.fromhex(ctHex)

print(ct)

key = ("keykeykeykeykeyk")
nonce = ("noncenon")

cipher = AES.new(key.encode(), AES.MODE_CTR, nonce=nonce.encode())

print(cipher.decrypt(ct))
exit()