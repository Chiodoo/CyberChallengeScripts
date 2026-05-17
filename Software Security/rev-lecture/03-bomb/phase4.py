from z3 import *

solver = Solver()
v2 = Int('v2')

# Costraint iniziale dal C: v2 <= 14 e non negativo
solver.add(v2 >= 0, v2 <= 14)

# Reimplementiamo la funzione C in z3
def func4(v2, O, I4):
    # CONDIZIONE DI USCITA PER PYTHON:
    # Ferma la costruzione dell'albero quando l'intervallo si incrocia (fine ricerca binaria)
    if O > I4:
        return 0
        
    # Usiamo // per la divisione intera come fa il C
    v3 = (I4 - O) // 2 + O
    
    # Costruiamo l'albero simbolico
    return If(v3 > v2,
              2 * func4(v2, O, v3 - 1),
              If(v3 < v2,
                 2 * func4(v2, v3 + 1, I4) + 1,
                 0))

# Vogliamo che il risultato di func4 sia 0
solver.add(func4(v2, 0, 14) == 0)

if solver.check() == sat:
    print(f"Fase 4 Soluzione v2: {solver.model()[v2]}")
else:
    print("Nessuna soluzione trovata.")