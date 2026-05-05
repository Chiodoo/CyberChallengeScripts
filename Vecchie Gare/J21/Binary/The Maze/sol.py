#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# This exploit template was generated via:
# $ pwn template the_maze
from pwn import *

# Set up pwntools for the correct architecture
exe = context.binary = ELF(args.EXE or 'the_maze')

# Many built-in settings can be controlled on the command-line and show up
# in "args".  For example, to dump all data sent/received, and disable ASLR
# for all created processes...
# ./exploit.py DEBUG NOASLR



def start(argv=[], *a, **kw):
    '''Start the exploit against the target.'''
    if args.GDB:
        return gdb.debug([exe.path] + argv, gdbscript=gdbscript, *a, **kw)
    if args.REMOTE:
        return remote("maze.challs.cyberchallenge.it", 9404)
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
# Stack:      Canary found
# NX:         NX enabled
# PIE:        PIE enabled
# FORTIFY:    Enabled
# SHSTK:      Enabled
# IBT:        Enabled

'''
  v2 = dword_4014;                              // V2 = 1
  v3 = dword_4010;                              // V3 = 1
  v4 = dword_404C;                              // v4 = 0
  v5 = 0;
  v6 = 0;
  v7 = 0;

  Inizialmente abbiamo queste variabili e per fare "cat flag.txt" devo avere v4=4, ci sono varie trasformazioni che possono portare v4=4, ma partendo da 0 devo intanto portarlo ad 1 per poter andare avanti nelle trasformazioni:

                if ( v2 == 17 && v3 == 6 )
              {
                v4 = 1;

Devo entrare in questa parte di codice, quindi portare v2 a 17 e v3 a 6, per entrare in quella parte dove fa il confronto devo usare come primo carattere la rappresentazione ascii di 27 : chr(27) = "\x1b" che sarebbe "ESC"

Navigando sulla mappa (non finendo su un muro o su una x, ma solo su spazi vuoti) faccio i seguenti aggiornamenti:
d --> down --> ++v3
r --> right --> ++v2
l --> left --> --v2
u --> up --> --v3

+-+
| |  <--- Start
| |
| +-----------------------------+
|                   X X X       |
| XXXXXXX X XXXXX X X X XXX XXXX|
|       X X     X&X     X   X   |
| XXXXX X X XXX XXXXX X X X X XX|
|   X X X X X       X X   X     |
| XXX XXXXX XXXXXXXXXXXXXXXXX XX|
|       X X                 X X |
|XX X XXX XXXXX X XXX X X XXXXX |
|   X         X X   X X X       |
|XXXXXX XXX X X X XXX XXXXXXXXXX|
| X       X X X X   X           |
| XXX X XXXXXXXXX XXX XXX XXX X |
|     X         X X   X X   X X |
|XX X X X XXX XXXXXXXXX X XXXXX +----------+
|   X X X X         X         X   Treasure |
+------------------------------------------+

Partendo dallo start devo finre dove sta "&", quindi il percorso è "dddrrrrrrrrrrrrrrrrdd"

In questo momento v4 è stato appena aggiornato a 1, il nostro obiettivo è portarlo a 4 per stampare la flag.

Posso aggiornarlo ulteriormente nel caso in cui:

        else if ( (_BYTE)next_instruction == 58 )
        {
          v4 = 2 * (v4 == 1);
          v5 = 1;
        }

Quindi il prossimo carattere deve esser la rappresentazione ascii è chr(58) = ":", a questo punto v4 = 2

Posso aggiornarlo ulteriormente nel caso in cui:
          case 'q':
            v4 = 3 * (v4 == 2);
            v5 = 1;
Quindi il prossimo carattere deve esser la rappresentazione ascii è "q", a questo punto v4 = 3

Posso aggiornarlo ulteriormente nel caso in cui:
        if ( (_BYTE)next_instruction == 33 )
        {
          v4 = 4 * (v4 == 3);
          v5 = 1;
        }
Quindi il prossimo carattere deve esser la rappresentazione ascii è chr(58) = "!", a questo punto v4 = 4

Ora la prossima istruzoine da eseguire è:

if ( (_BYTE)next_instruction == 10 )
          {
            if ( v4 == 4 )
            {
              if ( v7 )
                dword_4010 = v3;
              if ( v6 )
                dword_4014 = v2;
              if ( v5 )
                dword_404C = 4;
              system("cat flag.txt");
              exit(0);
            }

Quindi il carattere finale deve essere chr(10) = "\n":

La stringa finale dovrebbe risultare: "dddrrrrrrrrrrrrrrrrdd + chr(27) + :q!\n"

'''

io = start()

# Sto uscendo da vim?
payload = b"dddrrrrrrrrrrrrrrrrdd" + chr(27).encode() + b":q!" # L'invio lo faccio mettere da pwntools con sendline
print(f"Sto per uscire da vim: {payload}")

print(io.recvuntil(b"+------------------------------------------+").decode())
print(io.recvline().decode())
print(io.recvuntil(b"> ").decode())
io.sendline(payload)


io.interactive()
