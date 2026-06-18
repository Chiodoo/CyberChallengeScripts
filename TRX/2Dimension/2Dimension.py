import numpy as np

# In Python assegniamo semplicemente i valori usando np.array()
matrix = np.array([
  [ 10, 126, 19, 62, 80, 112, 94, 111, 30, 65 ],
  [ 203, 104, 56, 146, 157, 38, 81, 100, 94, 54 ],
  [ 158, 10, 51, 9, 127, 247, 243, 223, 245, 173 ],
  [ 251, 238, 232, 79, 221, 120, 150, 34, 22, 49 ],
  [ 15, 199, 140, 201, 225, 211, 175, 219, 35, 251 ],
  [ 219, 142, 52, 221, 197, 205, 94, 172, 235, 41 ],
  [ 140, 179, 217, 55, 11, 89, 177, 96, 49, 30 ],
  [ 146, 224, 134, 63, 71, 160, 108, 154, 74, 50 ],
  [ 118, 144, 44, 8, 210, 143, 103, 173, 162, 219 ],
  [ 117, 173, 117, 8, 205, 162, 195, 181, 228, 157 ]
])

checkycheck = np.array([
  [ 65269, 57536, 56325, 61096 ],
  [ 92191, 92686, 90453, 85444 ],
  [ 133063, 106367, 138521, 131143 ],
  [ 131996, 128025, 109172, 133243 ],
  [ 151970, 141133, 127649, 146360 ],
  [ 142569, 132407, 136420, 126395 ],
  [ 101726, 92762, 80393, 102650 ],
  [ 112678, 102661, 93252, 109302 ],
  [ 119063, 103914, 116173, 115656 ],
  [ 139951, 121070, 136303, 134476 ]
])

# METODO 1: Calcolo esplicito dell'inversa e moltiplicazione matriciale (@)
# matrix_inv = np.linalg.inv(matrix)
# result = matrix_inv @ checkycheck

# METODO 2: np.linalg.solve
# Dal punto di vista matematico ed algoritmico, calcolare esplicitamente l'inversa è meno efficiente 
# e più prono ad errori di approssimazione float. 
# Dato che stiamo risolvendo matrix * X = checkycheck, usiamo np.linalg.solve:
result = np.linalg.solve(matrix, checkycheck)

# Visto che sembra una challenge CTF (CyberChallenge), è molto probabile 
# che il risultato atteso sia composto da numeri interi (es. codici ASCII). 
# Arrotondiamo i float e convertiamo in interi:
final_result = np.round(result).astype(int)

flag = ""
for riga in final_result:
    for valore in riga:
        flag += chr(valore)

print("La matrice è")
print(flag)
