def xor(a,b):
    return bytes([(aa ^ bb) for aa, bb in zip(a, b)])

key = b'\xB2\x30\xBD\xDC\x10\x7A\xE1\x7B\x2C\x3B\xE2\xEC\x99\x01'
flag = b'\xD4\x5C\xDC\xBB\x6B\x1E\xD3\x4A\x4A\x5E\xD2\xDF\xAC\x7C'

print(f"Lunghezza della chiave: {len(key)} byte")
print(f"Lunghezza della flag: {len(flag)} byte")

print(xor(key,flag).decode())

