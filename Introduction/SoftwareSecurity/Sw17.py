from pwn import *
import numpy as np

def somma_numeri():


    r.recvuntil(b" somma questi numeri\n[")

    list_string = r.recvuntil(b"]", drop=True).decode()

    list = [int(numero) for numero in list_string.split(", ")]

    somma = str(np.sum(list))

    r.recvuntil(b"Somma? : ")

    r.sendline(somma.encode())


r = remote("software-17.challs.olicyber.it", 13000)
r.sendline(b"")

for _ in range(10):

    somma_numeri()


r.interactive()