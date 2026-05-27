from pwn import *
from hashlib import sha256



# io.sendlineafter(b"Password? ", b"a")
# io.recvuntil(b"Here's your andcrypted flag: ")
# flag_hex = io.recvline().decode().strip()

# flag_len = len(flag_hex) // 2
# print(flag_len)

# print(flag_hex)

flag_len = 32


result = b"43004040187414140a705400196c302025280120240113042001101330402055"
# io = remote("10.100.0.2", 30492)


# io.interactive()

k = int.from_bytes(sha256(b"").digest())
print(f"k: {k}")

