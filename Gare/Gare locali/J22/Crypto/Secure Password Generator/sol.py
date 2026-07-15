from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
from pwn import *

# cipherPWD = []

# with open("wordlist.txt", "r") as f:
#     passwords = f.readlines()
#     for pwd in passwords:

#         cipher = DES.new(key = b"\x00"*8, mode = DES.MODE_ECB)

#         pwdcipher = cipher.encrypt(pad(pwd.encode(), 8))
#         cipherPWD.append(pwdcipher.hex()[:12])

# r = remote("spg.challs.cyberchallenge.it", 9600)

# for pwd in cipherPWD:
    # print(f"Provo {pwd}")
    # response = r.recvuntil(b"> ").decode()
    # if "flag" in response:
    #     print(f"La password è {pwd}")
    #     break
    # else:
    #     print(response)

    # r.sendline(b"2")
    # print(r.recvuntil(b"Enter your username: ").decode())
    # r.sendline(b"admin")
    # print(r.recvuntil(b"Enter your password: ").decode())
    # r.sendline(str(pwd).strip().encode())



with open("wordlist.txt", "r") as f:
    r = remote("spg.challs.cyberchallenge.it", 9600)
    passwords = f.readlines()
    for pwd in passwords:
        pwdStripped = pwd.strip()

        cipher = DES.new(key = b"\x00"*8, mode = DES.MODE_ECB)

        pwdcipher = cipher.encrypt(pad(pwdStripped.encode(), 8)).hex()[:12]
        print(f"Provo {pwd} --> {pwdcipher}")
        print(r.recvuntil(b"> ").decode())

        r.sendline(b"2")
        print(r.recvuntil(b"Enter your username: ").decode())
        r.sendline(b"admin")
        print(r.recvuntil(b"Enter your password: ").decode())
        r.sendline(pwdcipher.encode())


