#!/usr/bin/env python3
# Solve per la challenge "morph" (CyberChallenge).
# Idea: il blob di codice contiene 23 stub da 17 byte. Solo lo stub 0 e' in chiaro;
# gli altri sono cifrati con XOR e si auto-decifrano a catena a runtime.
# La chiave dello stub a offset O e' (O & 0xff) -> INDIPENDENTE dall'input.
# Quindi possiamo decifrare tutto offline e leggere la costante del "cmp al, <c>"
# che sta sempre al byte +5 di ogni stub (prologo: 56 52 8a 07 3c <const> ...).

from pwn import *

e = ELF('./morph', checksec=False)

# Il puntatore globale a 0x202010 punta al blob (visto dalla rilocazione R_X86_64_RELATIVE -> 0xc78).
SRC_ADDR = 0xc78
SRC_LEN  = 0x2f5
blob = bytearray(e.read(SRC_ADDR, SRC_LEN))

flag = bytearray()
for i in range(23):
    off = 17 * i
    key = off & 0xff                       # chiave XOR = (17*i) & 0xff
    stub = bytes(b ^ key for b in blob[off:off+17])
    assert stub[:5] == bytes.fromhex('56528a073c'), f"prologo inatteso allo stub {i}"
    flag.append(stub[5])                    # byte +5 = immediato del 'cmp al, <const>'

flag = flag.decode()
log.success(f"FLAG = {flag}")

# Verifica dinamica (opzionale): il binario stampa il messaggio di successo solo
# se la flag e' corretta. Lo shuffle randomizza l'ordine ma il risultato e' invariante.
io = process(['./morph', flag])
print(io.recvall(timeout=2).decode(errors='replace'))
io.close()