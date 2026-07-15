#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# This exploit template was generated via:
# $ pwn template cha-cha
from pwn import *

# Set up pwntools for the correct architecture
exe = context.binary = ELF(args.EXE or 'cha-cha')

# Many built-in settings can be controlled on the command-line and show up
# in "args".  For example, to dump all data sent/received, and disable ASLR
# for all created processes...
# ./exploit.py DEBUG NOASLR



def start(argv=[], *a, **kw):
    '''Start the exploit against the target.'''
    if args.GDB:
        return gdb.debug([exe.path] + argv, gdbscript=gdbscript, *a, **kw)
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
# RELRO:      Full RELRO
# Stack:      No canary found
# NX:         NX enabled
# PIE:        PIE enabled
# SHSTK:      Enabled
# IBT:        Enabled
# Stripped:   No
# Debuginfo:  Yes




# Questa è la flag dove a cui ogni char è stato fatto un ror (right rotate) n volte quante il suo indice nella stringa

maybe = [
   67, 161,  82, 138, 183,  27, 161, 104,  95, 177, 
   26, 134, 245, 147, 204, 194, 108, 175, 220, 173, 
    3, 123, 209, 208,  95,  49,  78,  44,  83,  19, 
  224, 200,  55, 190
]


# Left rotate di b di n bits
def rotate_left(b, n, d: int):
    assert d % 8 == 0

    shift = n % d

    # Rotazione sinistra di n posizioni e maschera per tornare agli d bit
    # return ((b << shift) | (b >> (d - shift))) & ((1 << d) - 1)
    return ((b << shift) | (b >> (d - shift))) % (1 << d)

# Right rotate di b di n bits
def rotate_right(b, n, d: int):
    assert d % 8 == 0
    
    shift = n % d
    
    # Rotazione destra di n posizioni e maschera per mantenere gli d bit
    # return ((b >> shift) | (b << (d - shift))) & ((1 << d) - 1)
    return ((b >> shift) | (b << (d - shift))) % (1 << d)

result = ""

for i in range(len(maybe)):
    result += chr(rotate_left(maybe[i],i,8))

print(result)