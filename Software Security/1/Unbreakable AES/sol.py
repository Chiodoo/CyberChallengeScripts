def rotate_left(b, n):

    shift = n % 8

    # Rotazione sinistra di n posizioni e maschera per tornare agli 8 bit
    return ((b << shift) | (b >> (8 - shift))) & 0xFF


flag = bytearray()
j = 1
with open("flag.txt.aes", "rb") as f:
    while True:
        block = f.read(16)

        if not block:
            break

        for i in range(len(block)):
            current_byte = block[i]

            decrypted_byte = rotate_left(current_byte, j)
            flag.append(decrypted_byte)
            j += 1

    print(flag.decode())