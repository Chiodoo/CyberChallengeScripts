from pwn import *
from sage.all import *

r = remote("crypto-10.challs.olicyber.it", 30003)

modules = []

remainders = []

for _ in range(5):
    r.recvuntil(b"x % ") 

    line = r.recvline().decode().strip() 
    parts = line.split("=")
    
    modules.append(int(parts[0].strip()))
    remainders.append(int(parts[1].strip()))

r.recvuntil(b"x % ")
inc = int(r.recvuntil(b" = ? ",drop=True).decode())

x = crt(remainders, modules)


r.sendlineafter(b"", str(pow(x,1,inc)))
r.interactive()