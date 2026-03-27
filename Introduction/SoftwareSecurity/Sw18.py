from pwn import *

def pack(hex,bits):
    if bits == "32":
        return p32(hex)
    return p64(hex)

r = remote("software-18.challs.olicyber.it", 13001)

r.sendline(b"")

for _ in range(100):
    r.recvuntil(b"restituiscimi ")

    hex = r.recvuntil(b" packed a ",drop=True).decode()

    bits = r.recvuntil(b"-bit",drop=True).decode()

    r.sendafter(b"Result : ", pack(int(hex,16),bits))

r.interactive()