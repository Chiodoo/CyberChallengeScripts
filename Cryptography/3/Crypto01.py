from pwn import *
from sage.all import *

r = remote("gtn1.challs.cyberchallenge.it", 9060)

r.recvuntil(b"m = ")

m = int(r.recvline().decode())

r.recvuntil(b"c = ")
c =  int(r.recvline().decode())

r.recvuntil(b"n = ")
n = int(r.recvline().decode())

r.recvuntil(b"s = ")
s = int(r.recvline().decode())

i = 0
for i in range(50):
    s = pow(((m*s)+c),1,n)
    r.sendline(str(s).encode())


r.interactive()