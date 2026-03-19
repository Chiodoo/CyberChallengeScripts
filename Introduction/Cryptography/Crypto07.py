from Crypto.Util.Padding import pad
from Crypto.Cipher import DES, AES, ChaCha20
from Crypto.Random import get_random_bytes
from pwn import *

r = remote("crypto-07.challs.olicyber.it", 30000)

##########DES###############à

r.recvuntil(b"key.hex() = '")

hex_key = r.recvuntil(b"'", drop=True).decode()
key = bytes.fromhex(hex_key)

r.recvuntil(b"plaintext = '")
data = r.recvuntil(b"'", drop=True).decode()

r.recvuntil(b"Padding scheme = ")
padScheme = r.recvline(False).decode()

cipher = DES.new(key, DES.MODE_CBC)

paddedData = pad(data.encode(),8, style=padScheme)

hex_cipher_text = cipher.encrypt(paddedData).hex()

r.sendlineafter(b" (in esadecimale)? ", hex_cipher_text)

r.sendlineafter(b"Che IV hai utilizzato (in esadecimale)? ",cipher.iv.hex())

############AES####################à

r.recvuntil(b"plaintext = '")
data = r.recvuntil(b"'", drop=True).decode()

r.recvuntil(b"Padding scheme = ")
padScheme = r.recvuntil(b" (block size = 16)", drop=True).decode()

r.recvuntil(b"Segment size = ")
seg_size = int(r.recvline(False).decode())

key = get_random_bytes(32)

r.sendlineafter(b"Che chiave vuoi che usi (in esadecimale)? ", key.hex())

cipher = AES.new(key, AES.MODE_CFB, segment_size=seg_size)

paddedData = pad(data.encode(),16,style=padScheme)

hex_cipher_text = cipher.encrypt(paddedData).hex()

r.sendlineafter(b"il testo cifrato (in esadecimale)? ", hex_cipher_text)
r.sendlineafter(b"Che IV hai utilizzato (in esadecimale)? ",cipher.iv.hex())

#############ChaCha20##################

r.recvuntil(b"key.hex() = '")
hex_key = r.recvuntil(b"'", drop=True).decode()
key = bytes.fromhex(hex_key)

r.recvuntil(b"ciphertext.hex() = '")
hex_cipher_text = r.recvuntil(b"'", drop=True)

r.recvuntil(b"Nonce = cipher.nonce.hex() = '")
hex_nonce = r.recvuntil(b"'", drop=True)
nonce = bytes.fromhex(hex_nonce)

cipher = ChaCha20.new(key=key, nonce=nonce)

data = cipher.decrypt(bytes.fromhex(hex_cipher_text)).decode()

r.sendlineafter(b"il testo in chiaro (ASCII)? ", data)

r.interactive()