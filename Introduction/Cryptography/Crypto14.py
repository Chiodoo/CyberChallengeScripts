from Crypto.Hash import SHA3_384, SHA224, HMAC
from Crypto.PublicKey.DSA import import_key
from Crypto.Util.number import getPrime
from Crypto.Random.random import randrange
from pwn import *
from sage.all import *

def DsaRoutine():
    r.recvuntil(b"Corretto!")
    case = r.recvuntil(b" = ? ",drop=True).decode().strip()
    print(case)

    param = returnParam(dsaKey, case)

    r.sendline(param.encode())

def returnParam(key, case):
    if case == 'y':
        return str(key.y)
    elif case == "p":
        return str(key.p)
    elif case == "x":
        return str(key.x)
    elif case == "g":
        return str(key.g)
    elif case == "q":
        return str(key.q)
    else:
        print("Balatro\n")

r = remote("cr14.challs.olicyber.it", 30007)

r.recvuntil(b"msg = '")

msg = r.recvuntil(b"'",drop=True).decode()

hash_msg = SHA3_384.new(msg.encode())

r.sendlineafter(b"SHA3-384(msg) = ? (hex) ", hash_msg.hexdigest().encode())

r.recvuntil(b"key.hex() = '")

key_hex =  r.recvuntil(b"'",drop=True).decode()

key_byte = bytes.fromhex(key_hex)

r.recvuntil(b"msg = '")
msg = r.recvuntil(b"'",drop=True).decode()

h = HMAC.new(key_byte, msg.encode(), digestmod=SHA224)


r.sendlineafter(b"HMAC(msg) = ? (hex) ", h.hexdigest().encode())

# DSA key
r.recvuntil(b"key_.hex() = '")

key_hex =  r.recvuntil(b"'",drop=True).decode()
key_byte = bytes.fromhex(key_hex)

dsaKey = import_key(key_byte)

case = r.recvuntil(b" = ? ",drop=True).decode().strip()
print(case)

param = returnParam(dsaKey, case)

r.sendline(param.encode())

for _ in range(2):
    DsaRoutine()

r.recvuntil(b"Per favore dammi un numero primo da esattamente ")

bits = int(r.recvuntil(b" bit: ",drop=True).decode())

r.sendline(str(getPrime(bits)).encode())

r.recvuntil(b"p = ")

number = int(r.recvline().decode())

if is_prime(number):
    r.sendlineafter("p è primo (si/no)? ".encode(), b"si")
else:
    r.sendlineafter("p è primo (si/no)? ".encode(), b"no")



r.interactive()


