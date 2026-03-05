def xor(a, b):
    return bytes([x^y for x,y in zip(a,b)])

ciphertext = "104e137f425954137f74107f525511457f5468134d7f146c4c"

ciphertextBytes = bytes.fromhex(ciphertext)

ciphertextLen = len(ciphertextBytes)

for byte in range(256):
    print(xor(bytes.fromhex(ciphertext), bytes([byte]*25)))