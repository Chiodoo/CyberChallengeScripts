#from secret import FLAG
import itertools

def copy(v):
    return [[v[j][i] for i in range(len(v))] for j in range(len(v[0]))] 

def transpose(v):
    return [[v[j][i] for j in range(len(v))] for i in range(len(v[0]))] 

def inverse_rotate(v, k):
    k = k % len(v)

    if(k == 0):
        return v[:]

    return v[-k:] + v[:len(v)-k]

def decrypt(M, K): 
    M = copy(M)
    for _ in range(2):
        M = transpose(M)
        for i in range(len(K)):
            M[i] = inverse_rotate(M[i], K[i])
    return M




FLAG = "lc3b?4CdI}rCSTm{"

M = [list(FLAG[i:i+4]) for i in range(0, len(FLAG), 4)]

# range(4) mi da i vaori possibili (0, 1, 2, 3)
# repeat(4) mi dice quanti "spazi ha l'array" quindi in quanti spazi ruotare i valori possibili
for K in itertools.product(range(4), repeat=4):
    C = decrypt(M,K)

    for c in C:
        flag = "".join("".join(riga) for riga in C)

    if "CCIT{" in flag:
        print(flag)