import string
import time
from pwn import *




dict_chars = string.ascii_letters + string.digits + "_{}()"

# Stato iniziale
result = b"CCIT{"
best_score = 0

def connect_to_server():
    return remote("rev-chall.challs.cyberchallenge.it", 38211)

io = connect_to_server()

print(f"Inizio, flag: {result.decode()}")

while True:
    try:
        # Uso una flag booleana per capire se abbiamo trovato un carattere e dobbiamo riavviare il ciclo dal primo carattere del dizionario
        found_new_char = False 
        
        for c in dict_chars:
            io.recvuntil(b"flag: ")

            # Costruisco il test
            test_str = result + c.encode()
            test_bin = bin(int.from_bytes(test_str, "big"))

            io.sendline(test_bin.encode())

            # Ricevo il risultato
            io.recvuntil(b"rev_score = ")
            score_str = io.recvline().decode().strip()
            score = int(score_str)

            # Controllo se abbiamo migliorato il punteggio
            if score > best_score and len(test_bin) == score:
                best_score = score
                result += c.encode()
                print(f"Aggiornamento Flag: {result.decode()}")
                
                # Trovato il carattere giusto, esco dal for, per ripartire col nuovo prefisso aggiornato.
                found_new_char = True
                break 
        
        # Se arrivo alla fine del dizionario probabilmente ho trovato la flag
        if not found_new_char:
            if result.endswith(b"}"):
                print(f"Flag trovata completamente: {result.decode()}")
                break
            else:
                print("Nessun carattere valido trovato. Re-iterazione in corso...")

    # Gestione delle disconnessioni
    except (EOFError, pwnlib.exception.PwnlibException) as e:
        print(f"\nConnessione al server persa. Riconnessione in corso...")
        io.close()
        time.sleep(1) # Piccola pausa per non floodare il server
        if not result.endswith(b"}"):
            io = connect_to_server()
        else:
            print(f"La flag è: {result.decode()}")
            break
        print(f"Riconnesso. Riprendo da flag: {result.decode()}")