import subprocess
import string
import itertools
import signal
import sys

def fuzzer_segfault(executable_path):
    # Raccoglie tutti i caratteri stampabili (lettere, numeri, punteggiatura, spazi)
    # Rimuoviamo i caratteri di a capo (\n, \r, \x0b, \x0c) per evitare problemi con la riga di comando, 
    # mantenendo però i caratteri stampabili standard e lo spazio.
    chars = string.printable
    
    print(f"Avvio del brute-force sull'eseguibile: {executable_path}")
    print("Il programma si fermerà quando l'eseguibile NON andrà più in Segmentation Fault...\n")

    # Ciclo infinito che incrementa la lunghezza della stringa (1, 2, 3, ...)
    for length in itertools.count(1):
        # Genera tutte le combinazioni possibili per la lunghezza corrente
        for attempt in itertools.product(chars, repeat=length):
            # Unisce la tupla di caratteri in una singola stringa
            payload = "".join(attempt)
            
            try:
                # Esegue il programma passando il payload come argomento
                # stderr=subprocess.DEVNULL nasconde gli errori a schermo del segfault
                # stdout=subprocess.DEVNULL nasconde l'output standard del programma
                result = subprocess.run(
                    [executable_path, payload], 
                    stdout=subprocess.DEVNULL, 
                    stderr=subprocess.DEVNULL
                )
                
                # In Python, un returncode negativo indica che il processo è stato terminato da un segnale.
                # signal.SIGSEGV è 11, quindi -11 indica un Segmentation Fault.
                if result.returncode != -signal.SIGSEGV:
                    print("\n[+] SUCCESSO! Trovata una stringa che NON causa Segmentation Fault.")
                    print(f"[+] Payload valido: '{payload}'")
                    print(f"[+] Codice di uscita (return code): {result.returncode}")
                    return payload
                    
            except FileNotFoundError:
                print(f"\n[!] Errore: L'eseguibile '{executable_path}' non è stato trovato.")
                sys.exit(1)
            except Exception as e:
                print(f"\n[!] Si è verificato un errore inaspettato: {e}")
                sys.exit(1)

if __name__ == "__main__":
    # Sostituisci "./mio_programma" con il percorso reale del tuo eseguibile Linux
    percorso_eseguibile = "./flag_checker" 
    
    fuzzer_segfault(percorso_eseguibile)