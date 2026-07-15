import angr
import claripy

def solve_stdout_stdin(binary_path, success_string, avoid_string, max_len=20):
    project = angr.Project(binary_path, auto_load_libs=False)
    
    for length in range(1, max_len + 1):
        print(f"[*] Tentativo con lunghezza stdin: {length}")
        sym_input = claripy.BVS('stdin_input', length * 8)
        
        state = project.factory.entry_state(stdin=sym_input)

        
        # Funzioni custom per valutare lo stato
        def is_successful(state):
            stdout_output = state.posix.dumps(1) # 1 è il file descriptor di stdout
            return success_string.encode() in stdout_output
            
        def is_failed(state):
            stdout_output = state.posix.dumps(1) # 1 è il file descriptor di stdout
            return avoid_string.encode() in stdout_output
        

        # Vincolo l'input a solo caratteri ASCII stampabili (è opzionale)
        # for i in range(length):
        #     byte = sym_input.get_byte(i)
        #     state.solver.add(byte >= 0x20)
        #     state.solver.add(byte <= 0x7e)
        
        simgr = project.factory.simulation_manager(state)
        
        # Passo le funzioni invece degli indirizzi
        simgr.explore(find=is_successful, avoid=is_failed)
        
        if simgr.found:
            found_state = simgr.found[0]
            solution = found_state.solver.eval(sym_input, cast_to=bytes)
            print(f"[+] Payload trovato (Lunghezza {length}): {solution}")
            return solution
            
    print("[-] Nessun payload trovato.")
    return None


solve_stdout_stdin('./wiretap', 'flag{local_test_flag}', 'err')