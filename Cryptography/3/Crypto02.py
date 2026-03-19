from pwn import *
from sage.all import *

r = remote("gtn2.challs.cyberchallenge.it", 9061)

r.recvuntil(b"m = ")

m = int(r.recvline().decode())

r.recvuntil(b"n = ")
n = int(r.recvline().decode())

r.recvuntil(b"v[0] = ")
v_0 = int(r.recvline().decode())

r.recvuntil(b"v[1] = ")
v_1 = int(r.recvline().decode())

c = pow((v_1-m*v_0),1,n)

s = v_1
i = 2
for i in range(50):
    s = pow(((m*s)+c),1,n)
    r.sendline(str(s).encode())

r.interactive()
