from pwn import *

def turnNumber(number, bits, endianness):
    if bits == "32":
        return p32(number, endian=endianness)
    return p64(number,endian=endianness)


r = remote("piecewise.challs.cyberchallenge.it", 9110)


while r.recvuntil(b"Please send me "):
    case = r.recvuntil(b' ',drop=True)

    if case == b"an":
        r.recvuntil(b"just the byte 10)")
        r.send(b"\n")
    else:
        r.recvuntil(b"number ")

        n = int(r.recvuntil(b' as a ', drop=True).decode())

        nbits = r.recvuntil(b'-bit ',drop=True).decode()

        endian = r.recvuntil(b'-endian integer', drop=True).decode()

        r.send(turnNumber(n,nbits,endian))
    
    r.recvuntil(b"Partial flag: ")
    flag = r.recvline().decode()
    print(flag)


r.interactive()