from pwn import *
from sage.all import *

r = remote("crypto-09.challs.olicyber.it", 30002)

r.recvuntil(b"a = ")
a = int(r.recvuntil(b", b = ", drop=True).decode())
b = int(r.recvuntil(b", trova x,y tali che ", drop=True).decode())

mcd = gcd(a,b)

safeA = a//mcd
safeB = b//mcd

x = pow(safeA,-1,safeB)
y= (mcd - a*x)//b

r.sendlineafter(b"x = ? ", str(x))
r.sendlineafter(b"y = ? ", str(y))

r.interactive()
