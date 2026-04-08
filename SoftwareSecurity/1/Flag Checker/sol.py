#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# This exploit template was generated via:
# $ pwn template flag_checker
from pwn import *

# Set up pwntools for the correct architecture
exe = context.binary = ELF(args.EXE or 'flag_checker')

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

# Ho trovato questo array con cui viene eseguito un algoritmo di confronto

array =[
  84,
  195,
  290,
  395,
  479,
  580,
  694,
  746,
  862,
  963,
  1058,
  1163,
  1216,
  1311,
  1415,
  1500,
  1609,
  1706,
  1784,
  1879,
  1995,
  2043,
  2138,
  2252,
  2303,
  2370,
  2487,
  2569,
  2684,
  2785,
  2880,
  2980,
  3029,
  3147,
  3252,
  3362,
  3463,
  -1
]


# Rimuovo l'ultimo elemento
arr = array[:-1] 

# Inizializzo con il primo carattere
flag = chr(arr[0])

# Ciclo dal secondo elemento (indice 1) fino alla fine
for i in range(1, len(arr)):
    # L'elemento attuale meno il precedente
    flag += chr(arr[i] - arr[i-1])


print(f"CCIT{{{flag}}}")

