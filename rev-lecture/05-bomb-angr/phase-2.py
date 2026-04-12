import angr
import logging
import claripy
import pdb
import resource
import time

proj = angr.Project('bomb')

start = 0x400F0A # Parto da dopo read_six_numbers perchè sennò ci sono troppe possibili soluzioni
avoid = 0x40143A
end = 0x400F42

state = proj.factory.blank_state(addr=start)

# Array con 6 variabili simboliche intere da 32 bit (4 byte) ognuna
nums = [claripy.BVS(f"num_{i}", 32) for i in range(6)]

# Leggiamo l'indirizzo attuale dello stack pointer
stack_addr = state.regs.rsp

for i in range(6):
    state.memory.store(stack_addr + (i * 4), nums[i], endness=proj.arch.memory_endness)

pg = proj.factory.simulation_manager(state)

start_time = time.time()
pg.explore(avoid=avoid, find=end)

if len(pg.found) > 0:
    print("\n[+] Bazinga! Reached the target")
    found_state = pg.found[0]
    
    solution = []
    for i in range(6):
        # Valutiamo il valore numerico (intero) risolto da angr
        val = found_state.solver.eval(nums[i])
        solution.append(str(val))
    
    print("Solution: " + " ".join(solution))
else:
    print("\n[-] Nessun percorso trovato.")

print(f"Elapsed time: {round(time.time() - start_time, 3)} secondi")

print()
print("Memory usage: " +
      str(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024) + " MB")
