#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# This exploit template was generated via:
# $ pwn template arraymaster1
from pwn import *

# Set up pwntools for the correct architecture
exe = context.binary = ELF(args.EXE or 'arraymaster1')

# Many built-in settings can be controlled on the command-line and show up
# in "args".  For example, to dump all data sent/received, and disable ASLR
# for all created processes...
# ./exploit.py DEBUG NOASLR



def start(argv=[], *a, **kw):
    '''Start the exploit against the target.'''
    if args.GDB:
        return gdb.debug([exe.path] + argv, gdbscript=gdbscript, *a, **kw)
    if args.REMOTE:
        return remote("arraymaster1.challs.cyberchallenge.it", 9125)
    else:
        return process([exe.path] + argv, *a, **kw)

# Specify your GDB script here for debugging
# GDB will be launched if the exploit is run via e.g.
# ./exploit.py GDB
gdbscript = '''
tbreak main
continue
'''.format(**locals())

#===========================================================
#                    EXPLOIT GOES HERE
#===========================================================
# Arch:     amd64-64-little
# RELRO:      Partial RELRO
# Stack:      Canary found
# NX:         NX enabled
# PIE:        No PIE (0x400000)
# FORTIFY:    Enabled
# SHSTK:      Enabled
# IBT:        Enabled
# Stripped:   No

type_int = [-1, 8, 16, 32, 64]
type_uint = []

for i in type_int:
    unsigned =  i+ 2**64
    print(f"Signed int {i}")
    print(f"Signed int hex {hex(i)}")
    print(f"Unsigned int {unsigned}")
    print(f"Binary representation: {bin(unsigned)}")
    print(f"Hexadecimal representation: {hex(unsigned)}")

# HEAP FOTTUTO OVERFLOW


# io = start()


# io.interactive()

