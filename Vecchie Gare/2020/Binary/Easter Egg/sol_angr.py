import angr
import sys
import claripy 



def solve_for_length(binary_path, length):
    """Esegue Angr per una specifica lunghezza di input."""
    # Ricarico il progetto ogni volta per avere uno stato pulito
    project = angr.Project(binary_path, auto_load_libs=False, selfmodifying_code=True)

    # Creo i byte simbolici per la lunghezza corrente
    flag_chars = [claripy.BVS(f"char_{i}", 8) for i in range(length)]
    arg1 = claripy.Concat(*flag_chars)

    # Creo lo stato passando gli argomenti
    state = project.factory.entry_state(args=[binary_path, arg1])


    # Aggiungo i vincoli base sui caratteri (escludo byte non stampabili)
    for char in flag_chars:
        state.solver.add(char >= 0x20)
        state.solver.add(char <= 0x7e)

    # Definisco gli indirizzi chiave
    # start_addr = 0x401122  # Decommento in caso voglia partire da una funzione particolare e non dall'inizio
    find_addr = 0x400868     # L'indirizzo della funzione "win"
    avoid_addr = 0x40084C   # L'indirizzo della funzione "lose"

    # Se volessi far partire da un indirizzo arbitratio con argomento allora:
    # state = project.factory.call_state(start_addr, arg1)

    simgr = project.factory.simulation_manager(state)
    simgr.explore(find=find_addr, avoid=avoid_addr)

    # Se trovo una soluzione per questa lunghezza la restituisco
    if simgr.found:
        solution_state = simgr.found[0]
        solution = solution_state.solver.eval(arg1, cast_to=bytes)
        return solution
    
    return None

def main():
    binary_path = "./easter_egg"
    print("[*] Inizio la ricerca della lunghezza simbolica...")


    for current_len in range(0, 20):
        print(f"[*] Test in corso con lunghezza: {current_len}...")
        
        result = solve_for_length(binary_path, current_len)
        
        if result:
            print("\n[+] ==========================================")
            print(f"[+] VITTORIA! Lunghezza corretta trovata: {current_len}")
            print(f"[+] Flag calcolata: {result.decode('utf-8', errors='ignore')}")
            print("[+] ==========================================\n")
            break  # Flag trovata
        
if __name__ == '__main__':
    main()