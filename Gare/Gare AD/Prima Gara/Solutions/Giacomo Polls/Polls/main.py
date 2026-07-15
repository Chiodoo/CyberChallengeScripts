import time, datetime
import subprocess
from math import floor

TICK_INTERVAL = 120 
# start_ts = 1775824200
start_ts = 1775892600
end_ts = start_ts + (TICK_INTERVAL * 105)

def main():
    global end_ts
    cur_ts = time.time()

    while True:
        cur_r = str(floor((time.time() - start_ts) / TICK_INTERVAL))
        print(f"[*] Round {cur_r}")
        subprocess.run(["python", "sol.py", cur_r])
        
        end_ts = time.time()

        slep = max(0,TICK_INTERVAL - end_ts + cur_ts)
        print(f"[*] Sleeping for round {cur_r}: {slep}")
        time.sleep(slep)
        cur_ts = time.time()
        

main()
