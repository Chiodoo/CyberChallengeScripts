from pwn import *
from sage.all import *

def discreteLog(number, base, module):
    Zn = Zmod(module)
    return Zn(number).log(base)

r = remote("crypto-12.challs.olicyber.it", 30005)

r.sendlineafter(b"quanti numeri positivi minori di p sono coprimi con p? ", "p-1".encode())

for _ in range(2):
    r.recvuntil(b"logaritmo discreto di ")

    # Calcolo logaritmo discreto
    n = int(r.recvuntil(b" in base ",drop=True).decode())
    base = int(r.recvuntil(b" (mod ",drop=True).decode())
    mod = int(r.recvuntil(b")? ",drop=True).decode())

    print(n)
    print(base)
    print(mod)

    result = str(discreteLog(n,base,mod)).encode()

    r.sendline(result)

r.recvuntil(b"Parametri pubblici: p = ")
p = int(r.recvuntil(b", g = ",drop=True).decode())
g = int(r.recvuntil(b".",drop=True).decode())
r.recvuntil("La mia chiave pubblica è ".encode())
PubKeyA = int(r.recvuntil(b".",drop=True).decode())


prime = 17


PubKeyB = pow(g,prime,p)

r.sendlineafter("tua chiave pubblica? ",str(PubKeyB).encode())

# SK = Shared Key
SK = pow(PubKeyA,prime,p)
r.sendlineafter("Grazie! Qual è la nostra chiave condivisa? ".encode(), str(SK).encode())

r.interactive()

# Essendo piccolo il modulo, p  = 197, posso usare il logaritmo discreto per trovare a e rompere l'algoritmo
# Definisco il campo finito di ordine P
# F = GF(p)

# Calcoliamo il logaritmo discreto per trovare la chiave privata originale (a)
# Cerchiamo l'esponente 'a' tale che g^a = A mod p
# a_cracked = discrete_log(F(A), F(g))





# Se p è primo, quanti numeri positivi minori di p sono coprimi con p?
# p-1
###########################
# Qual è il logaritmo discreto di 32768 in base 2 (mod 288055587704637771578032607930653107451)?
# sage: Zn = Zmod(288055587704637771578032607930653107451)
# sage: Zn(32768).log(2)
# 15
##########################
# Qual è il logaritmo discreto di 16 in base 5 (mod 97)?
# sage: Zn = Zmod(97)
# sage: Zn(16).log(5)
# 40
#########################
# Per concludere, mettiamoci d'accordo su un segreto condiviso!
# Parametri pubblici: p = 89, g = 2.
# La mia chiave pubblica è 16.
########################
