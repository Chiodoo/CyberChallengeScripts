import time
import requests
import re
import attack
import time
import concurrent.futures
import datetime

# Team info CHANGE THIS
TEAM_ID = 64
TEAM_TOKEN = '173647db7aa74d5c6c9c80e5865b678f'

# Constants
VM_IP = f"10.60.{TEAM_ID}.1"
NOP_IP = "10.60.0.1"
TICK_SECONDS = 120
FLAG_FORMAT = re.compile(r"^[A-Z0-9]{31}=$")
FLAG_VALIDITY = TICK_SECONDS*5
SUBMITTER = "http://10.10.0.1:8080/flags"
FLAG_IDS = "http://10.10.0.1:8081/flagIds"
HOW_MANY_TEAMS = 85

# Flag cache: {flag: current_tick}
flag_cache = {}

MAX_THREADS = 12

# Return a string containing infos about the flag: Round, Team and Service
# If the string given is not a flag return "Not a vlaid flag"
def _info_flag(s: str) -> str:
    if bool(FLAG_FORMAT.match(s)):
        round_number = int(s[0:2], 36)
        team_number = int(s[2:4], 36)
        service_number = int(s[4:6], 36)
        return f"Round: {round_number}\nTeam: {team_number}\nService: {service_number}"
    else:
        return "Not a valid flag"

# Pulisce le flag scadute e ritorna solo quelle consegnabili nel tick corrente
# Una flag acquisita nel tick N può essere consegnata da N+1 a N+5
def _get_submittable_flags(current_tick: int) -> list[str]:
    global flag_cache
    submittable = []
    expired = []
    
    for flag, acquired_tick in flag_cache.items():
        if acquired_tick + 1 <= current_tick <= acquired_tick + 5:
            submittable.append(flag)
        elif current_tick > acquired_tick + 5:
            expired.append(flag)
    
    for flag in expired:
        del flag_cache[flag]
    
    return submittable


# Registra una flag come acquisita nel tick corrente
def _register_flag(flag: str, current_tick: int) -> None:
    if flag not in flag_cache:
        flag_cache[flag] = current_tick


# Submit a single flag to the submitter
# If the flag is valid, it will be submitted, otherwise it will be discarded
# Return an array of one JSON object or ""
def _submit_flags(current_tick: int) -> str:
    submittable = _get_submittable_flags(current_tick)
    valid = [flag for flag in submittable if "Not a valid flag" not in _info_flag(flag)]
    
    if not valid:
        return ""
    
    headers = {'X-Team-Token': TEAM_TOKEN}
    try:
        response = requests.put(SUBMITTER, json=valid, headers=headers, timeout=5)
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"[!] Errore verso il Gameserver in fase di submit: {e}")
        return ""


# Get the flag ids for a given service, team and round
# If the service, team or round is None, it will be ignored in the query
# Return a JSON object containing the flag ids for the given parameters 
def _get_global_flag_ids() -> dict:
    """Scarica tutte le flagIds globalmente ad inizio tick."""
    try:
        response = requests.get(FLAG_IDS, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"[!] Errore fetch flagIds: {e}")
        return {}


# Get the list of ative team ids from the info endpoint
# Return a list of team ids or an empty list if there was an error
def _get_all_team_ids() -> list[int]:
    return [a for a in range(1,HOW_MANY_TEAMS+1) if a != TEAM_ID]

def _get_current_tick() -> int:
    now = datetime.datetime.now()
    start_time = now.replace(hour=14, minute=30, second=0, microsecond=0)
    if now < start_time:
        return 0
    delta_seconds = (now - start_time).total_seconds()
    return int(delta_seconds // TICK_SECONDS)

def chunk_list(lst: list, n: int) -> list:
    """Divide una lista in 'n' chunk quasi uguali."""
    if n <= 0 or not lst: return [lst]
    chunk_size = max(1, len(lst) // n)
    # Crea i chunk
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]

def exploit_worker(service_name: str, exploit_fn, team_chunk: list, service_flagids: dict) -> list:
    """
    Worker in esecuzione nel thread.
    Prende un gruppo di team IP, estrae le flagId e lancia l'exploit.
    Ritorna una lista di tutte le flag trovate nel suo chunk.
    """
    found_flags = []
    
    for tid in team_chunk:
        ip = f"10.60.{tid}.1"
        
        # 1. Estrazione del flag_id specifico per questo team e servizio
        # Navigazione sicura del JSON per evitare KeyError
        team_data = service_flagids.get(str(tid), {})
        
        flag_id_info = {}
        if team_data:
            # Troviamo il tick più alto (più recente) disponibile
            latest_tick = max(map(int, team_data.keys()))
            flag_id_info = team_data[str(latest_tick)]

        # 2. Lancio dell'exploit
        try:
            # Passiamo all'exploit l'IP, il Team ID e il dizionario flag_id preparato
            flags = exploit_fn(ip, tid, flag_id_info)
            if flags:
                found_flags.extend(flags)
        except Exception as e:
            # Se la patch nemica causa un crash grave, catturiamo l'eccezione
            # per evitare che il worker muoia e skippi gli altri IP nel chunk.
            pass
            
    return found_flags

def main():
    print("=== Sistema di Attacco Multithread Avviato ===")
    
    # Inizializziamo il pool di thread (si riutilizzerà tra un tick e l'altro)
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        
        while True:
            current_tick = _get_current_tick()
            print(f"\n--- Tick {current_tick} ---")
            start_time = time.time()
            
            team_ids = _get_all_team_ids()
            global_flagids = _get_global_flag_ids()
            
            num_services = len(attack.EXPLOITS)
            if num_services == 0:
                print("[!] Nessun exploit registrato.")
                time.sleep(TICK_SECONDS)
                continue

            # Suddivisione equa dei thread per i servizi
            threads_per_service = MAX_THREADS // num_services
            futures = []

            # Pianificazione dei Task
            for service_name, exploit_fn in attack.EXPLOITS:
                # Suddividiamo i team_ids nel numero di thread allocati per questo servizio
                team_chunks = chunk_list(team_ids, threads_per_service)
                
                for chunk in team_chunks:
                    # Submit al ThreadPoolExecutor
                    future = executor.submit(
                        exploit_worker, 
                        service_name, 
                        exploit_fn, 
                        chunk, 
                        global_flagids[service_name]
                    )
                    futures.append(future)

            # Raccolta dei risultati (Barriera di sincronizzazione)
            # Aspettiamo che tutti i thread finiscano il loro lavoro
            tick_flags = []

            # Decidiamo un tempo massimo di attesa.
            # Se il tick dura 120 secondi, aspettiamo al massimo 105 secondi, 
            # lasciando 15 secondi per fare il submit e prepararsi al tick dopo.
            max_wait_time = TICK_SECONDS - 15
            
            try:
                # as_completed restituirà i future man mano che finiscono. 
                # Se passa max_wait_time, lancia un TimeoutError.
                for future in concurrent.futures.as_completed(futures, timeout=max_wait_time):
                    try:
                        tick_flags.extend(future.result())
                    except Exception as exc:
                        print(f"[!] Eccezione non gestita risalita dal worker: {exc}")
                        
            except concurrent.futures.TimeoutError:
                print("\n[!!!] ATTENZIONE: Timeout Globale raggiunto!")
                print("[!!!] Alcuni exploit sono in HANG. Ignoro i thread bloccati per non perdere il tick.")
            
            print(f"[INFO] Exploitation completata. Trovate {len(tick_flags)} flag globali.")

            # Registrazione nella cache per l'invio ritardato (da N+1 a N+5)
            for flag in tick_flags:
                _register_flag(flag, current_tick)
            
            # Recupero flag valide e invio massivo
            submittable = _get_submittable_flags(current_tick)
            print(f"[SUBMIT] Flag in cache pronte per l'invio: {len(submittable)}")
            
            if submittable:
                result = _submit_flags(current_tick)
                if result:
                    print(f"[SUBMIT] Risposta dal server:\n{result}")

            # Calcolo attesa per il prossimo tick
            elapsed = time.time() - start_time
            sleep_time = TICK_SECONDS - elapsed if elapsed < TICK_SECONDS else 0
            print(f"[INFO] Tick completato in {elapsed:.2f}s. Attendo {sleep_time:.2f}s...")
            time.sleep(sleep_time)

if __name__ == "__main__":    
    main()