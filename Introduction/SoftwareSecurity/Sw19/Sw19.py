from pwn import *

exe = ELF("./sw-19")

if args.REMOTE:
	r = remote("software-19.challs.olicyber.it", 13002)
else:
	r = process([exe.path])

# $ ./script.py REMOTE
# $ ./script.py
r.sendline(b"")
for _ in range(20):
	r.recvuntil(b"-> ")
	func = r.recvuntil(b": ",drop=True).decode()
	r.sendline(hex(exe.symbols[func]).encode())
	
r.interactive()