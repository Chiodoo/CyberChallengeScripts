#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# This exploit template was generated via:
# $ pwn template minuscole_cave_adventure
from pwn import *
import struct

# Set up pwntools for the correct architecture
exe = context.binary = ELF(args.EXE or 'minuscole_cave_adventure')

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
# Arch:     i386-32-little
# RELRO:      Full RELRO
# Stack:      Canary found
# NX:         NX enabled
# PIE:        PIE enabled
# Stripped:   No

'''
  parameters[10] = __readgsdword(0x14u);
  parameters[0] = 0;
  parameters[1] = "key";
  parameters[2] = "a key";
  parameters[3] = 3;
  parameters[4] = "rock";
  parameters[5] = "a rock";
  parameters[6] = 2;
  parameters[7] = "flag";
  parameters[8] = "a flag";
  parameters[9] = 4;
'''

signature = -870790120    # Variabile "buf"

array = [3,2,4]     # Sono tutti sommati +1 gli oggetti

count = 4   # Parto dalla stanza 4
for i in range(3):
    array[i] = array[i] + 1
    count+=1982*array[i]

array.insert(0, signature)
array.insert(1,4)   # Sto nella stanza del tesoro

array.append(count)

print(str(type(array)) + " " + str(array))



with open("treasure_room", "wb") as f:
    for num in array:
        # '<i' significa: '<' Little-Endian, 'i' intero a 32-bit con segno
        byte_pack = struct.pack('<i', num)
        f.write(byte_pack)

print("Vai a vincere")

