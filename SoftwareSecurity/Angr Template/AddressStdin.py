import angr
import claripy

def solve_addr_stdin(binary_path, win_addr, avoid_addr, max_len=20):
    project = angr.Project(binary_path, auto_load_libs=False)
    
    # Crescita telescopica della lunghezza del payload
    for length in range(1, max_len + 1):
        print(f"[*] Tentativo con lunghezza stdin: {length}")
        
        sym_input = claripy.BVS('stdin_input', length * 8)
        
        # Passo il vettore simbolico allo stdin
        state = project.factory.entry_state(stdin=sym_input)
        
        simgr = project.factory.simulation_manager(state)
        simgr.explore(find=win_addr, avoid=avoid_addr)
        
        if simgr.found:
            found_state = simgr.found[0]
            solution = found_state.solver.eval(sym_input, cast_to=bytes)
            print(f"[+] Payload trovato (Lunghezza {length}): {solution}")
            return solution
            
    print("[-] Nessun payload trovato.")
    return None


solve_addr_stdin('./binary', 0x0000, 0x0000)