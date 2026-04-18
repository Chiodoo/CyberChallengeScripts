#Viene confrontato il mio input, carattere per carattere con un array che contiene dei valori e devo verificare se il mio carattere 
#al quadrato è uguale al valore nell'array.

array = [48, 120, 98, 97, 100, 99, 48, 102, 102, 101, 0]

flag = ""

for i in range(len(array)):
    flag += chr(array[i])

print(flag)
