#!/bin/env python3
# TUTTI I COMMENTI SONO STATI AGGIUNTI DA ME PER UNA MIGLIORE COMPRENSIONE
from secret import FLAG, K

assert(len(K) == 4)

M = [list(FLAG[i:i+4]) for i in range(0, len(FLAG), 4)]

# range(0, len(FLAG), 4) significa che il range va da 0 fino alla lunghezza della flag, facendo salti da 4
# list(FLAG[i:i+4]) fa lo slicing, prendengo porzioni di FLAG dall'indice i fino all'indice i+4, quindi prende blocchi di 4 caratteri alla volta
# Praticamente sto dividendo la flag in una matrice dove ogni riga rappresenta il gruppo di 4 caratteri della flag

def copy(v):
    return [[v[j][i] for i in range(len(v))] for j in range(len(v[0]))] 

def transpose(v):
    return [[v[j][i] for j in range(len(v))] for i in range(len(v[0]))] 

def rotate(v, k):
    k = k % len(v)
    return v[k:] + v[:k]

def cipher(M, K):
    M = copy(M)
    for _ in range(2):
        for i in range(len(K)):
            M[i] = rotate(M[i], K[i])
        M = transpose(M)
    return M

C = cipher(M, K)

for c in C:
    print("".join(c))
