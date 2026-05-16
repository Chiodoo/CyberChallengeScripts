import angr
import claripy

def solve_addr_argv(binary_path, win_addr, avoid_addr, max_len=20):
    project = angr.Project(binary_path, auto_load_libs=False)
    
    # Crescita telescopica della lunghezza del payload
    for length in range(1, max_len + 1):
        print(f"[*] Tentativo con lunghezza argomento: {length}")
        
        # Creo un vettore di bit simbolico di dimensione (length * 8 bit)
        sym_arg = claripy.BVS('arg1', length * 8)
        
        # Inizializziamo lo stato passando il parametro simbolico tramite argv
        state = project.factory.entry_state(args=[binary_path, sym_arg])
        
        # Vincolo l'input a solo caratteri ASCII stampabili (è opzionale)
        for i in range(length):
            byte = sym_arg.get_byte(i)
            state.solver.add(byte >= 0x20)
            state.solver.add(byte <= 0x7e)
            
        simgr = project.factory.simulation_manager(state)
        simgr.explore(find=win_addr, avoid=avoid_addr)
        
        if simgr.found:
            found_state = simgr.found[0]
            # Valutiamo il parametro simbolico per ottenere la flag/payload
            solution = found_state.solver.eval(sym_arg, cast_to=bytes)
            print(f"[+] Payload trovato (Lunghezza {length}): {solution}")
            return solution
            
    print("[-] Nessun payload trovato.")
    return None


solve_addr_argv('./binary', 0x0000, 0x0000)