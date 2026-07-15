import string
from pwn import *

dict = string.printable

print(bin(int.from_bytes(b"CCIT{", "big")))

io = remote("rev-chall.challs.cyberchallenge.it", 38211)

best = 0
# result = b"CCIT{"
# result = b"CCIT{4nd_th3"
# result = b"CCIT{4nd_th3_b3st_r3v"
# result = b"CCIT{4nd_th3_b3st_r3v_pl4y3r"
# result  = b"CCIT{4nd_th3_b3st_r3v_pl4y3r_4w4rd_g"
result = b"CCIT{4nd_th3_b3st_r3v_pl4y3r_4w4rd_g03s_t0_d5"


# print(bin(int.from_bytes(result, "big")))
# print(bin(int.from_bytes(result+b"a", "big")))


while True:
    for c in dict:
        io.recvuntil(b"flag: ")

        test = bin(int.from_bytes(result + c.encode(), "big"))

        io.sendline(test.encode())

        print(io.recvuntil(b"rev_score = ").decode())

        score = int(io.recvline().decode().strip())
        # print(score)

        if score > best and len(test) == score:
            best = score
            result += c.encode()
            print(result.decode())


    