from pwn import *

r = remote("cyberchallenge.diag.uniroma1.it", 5005)

r.sendlineafter(b"choice: ", "1") # Quando arriva la parola "choiche: " manda "1"

r.recvuntil(b"Encrypted Flag (as hex): ") # Vai avangti finchè non arrivi a "Encrypted Flag (as hex): "

ctHex = r.recvline(False).decode() # Leggo quello dopo il puntatore fino a dove si è fermato fino a fine riga

ct = bytes.fromhex(ctHex)

print(ct)
exit()

