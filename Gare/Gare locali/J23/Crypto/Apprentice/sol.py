from Crypto.Hash import SHA3_384
import string


def enc(plain):
    # res = b''
    # for c in plain:
    res = SHA3_384.new(bytes([c])).digest()[:2]
    return res.hex()


printable = string.printable.encode()
print(printable)

result = ""
real_flag = ""

with open('./apprentice_output.txt') as f:
    flag_encoded = f.read().strip()
    print(f"Read flag: {flag_encoded}")


while True:
    for c in printable:
        char_encoded = enc(c)
        partial = result + char_encoded
        #print(f"Partial wrong: {partial}")
        if flag_encoded.startswith(partial):
            print(c)
            result += enc(c)
            real_flag += chr(c)
            print(f"La vera flag è {real_flag}")
            break
            