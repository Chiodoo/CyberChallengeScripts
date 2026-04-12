import time
import requests
import re
import json
import AD.attack as attack 
import time
import datetime

# Team info CHANGE THIS
TEAM_ID = 64
TEAM_TOKEN = '904fa130adba8d8c862d3710f61ab7ac'

# Constants
VM_IP = f"10.60.{TEAM_ID}.1"
NOP_IP = "10.60.0.1"
TICK_SECONDS = 120
FLAG_FORMAT = re.compile(r"^[A-Z0-9]{31}=$")
FLAG_VALIDITY = TICK_SECONDS*5
SUBMITTER = "http://10.10.0.1:8080/flags"
FLAG_IDS = "http://10.10.0.1:8081/flagIds"
INFO = "http://10.10.0.1:8081"
STARTING_TICK = 78

# Flag cache: {flag: (timestamp_acquired, tick_acquired)}
flag_cache = {}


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
            # Flag ancora nel periodo di validità
            submittable.append(flag)
        elif current_tick > acquired_tick + 5:
            # Flag scaduta, da rimuovere
            expired.append(flag)
    
    # Rimuove le flag scadute dalla cache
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
    
    # Ottiene solo le flag consegnabili e pulisce le scadute
    submittable = _get_submittable_flags(current_tick)
    
    # Filtra solo le flag valide
    valid = []
    for flag in submittable:
        if "Not a valid flag" not in _info_flag(flag):
            valid.append(flag)
        else:
            print(f"[INFO] {flag} is not a valid flag, not submitting")
    
    if not valid:
        return ""
    
    headers = {
        'X-Team-Token': TEAM_TOKEN
    }
    
    # Aggiungiamo un blocco try-except per resistere ai lag del gameserver
    try:
        response = requests.put(SUBMITTER, json=valid, headers=headers, timeout=5)
        return response.text
    except requests.exceptions.Timeout:
        print("[!] Timeout Gameserver! Il server è intasato. Le flag rimangono in cache, riproverò al prossimo tick.")
        return ""
    except requests.exceptions.RequestException as e:
        print(f"[!] Errore di rete verso il Gameserver: {e}. Riproverò al prossimo tick.")
        return ""


# Submit a batch of flag to the submitter
# If one flag is valid, it will be submitted, otherwise it will be discarded
# Return an array of JSON objects, one for each sent flag
def _submit_flags(current_tick: int) -> str:
    
    # Ottiene solo le flag consegnabili e pulisce le scadute
    submittable = _get_submittable_flags(current_tick)
    
    # Filtra solo le flag valide
    valid = []
    for flag in submittable:
        if "Not a valid flag" not in _info_flag(flag):
            valid.append(flag)
        else:
            print(f"[INFO] {flag} is not a valid flag, not submitting")
    
    if not valid:
        return ""
    
    headers = {
        'X-Team-Token': TEAM_TOKEN
    }
    
    return requests.put(SUBMITTER, json=valid, headers=headers, timeout=5).text


# Get the flag ids for a given service, team and round
# If the service, team or round is None, it will be ignored in the query
# Return a JSON object containing the flag ids for the given parameters 
def _get_flag_ids(service: str, team: int, round: int) -> str:
    params = {}
    if service is not None:
        params["service"] = service
    if team is not None:
        params["team"] = team
    if round is not None:
        params["round"] = round

    try:
        response = requests.get(FLAG_IDS, params=params, timeout=5)
        response.raise_for_status() # Lancia un'eccezione se il server risponde con un errore (es. 500, 502)
        return response.text
    except requests.exceptions.Timeout:
        print("[!] Timeout Gameserver durante la richiesta a flagIds! Il server sta laggando.")
        return "{}"
    except requests.exceptions.RequestException as e:
        print(f"[!] Errore di connessione a flagIds: {e}")
        return "{}"


# Get the list of ative team ids from the info endpoint
# Return a list of team ids or an empty list if there was an error
def _get_all_team_ids() -> list[int]:
    try:
        return [a for a in range(85)]
    except Exception as e:
        print(f"[ERROR] Impossibile recuperare la lista dei team: {e}")
        return []


# Return the IP of the VM from its team id
def _team_ip(team_id: int) -> str:
    return f"10.60.{team_id}.1"


# Run the given exploit function on all teams except our own 
# Return a list of all flags found
def _run_exploit_on_all_teams(exploit_fn, team_ids: list[int], current_tick: int) -> list[str]:
    all_flags = []

    for tid in team_ids:
        if tid == TEAM_ID:
            continue

        ip = _team_ip(tid)
        print(f"  [→] Team {tid} ({ip})", end=" ... ")

        try:
            flags = exploit_fn(ip)
            if flags:
                print(f"{len(flags)} flag")
                # Registra tutte le flag acquisite nel tick corrente
                for flag in flags:
                    _register_flag(flag, current_tick)
                all_flags.extend(flags)
            else:
                print("nessuna flag")
        except Exception as e:
            print(f"errore: {e}")

    return all_flags

def _get_current_tick() -> int:
    """
    Calcola il tick assoluto basandosi sull'orario di sistema.
    Assume che la gara inizi alle 09:30 del giorno corrente e che 
    ogni tick duri TICK_SECONDS (120s).
    """
    now = datetime.datetime.now()
    
    # Crea un oggetto datetime per le 09:30 di oggi
    start_time = now.replace(hour=9, minute=30, second=0, microsecond=0)
    
    # Se facciamo partire lo script prima delle 9:30, la gara non è ancora iniziata
    if now < start_time:
        return 0
        
    # Calcola i secondi totali passati dalle 9:30
    delta_seconds = (now - start_time).total_seconds()
    
    # Divide per la durata del tick (120) e prende la parte intera
    current_tick = int(delta_seconds // TICK_SECONDS)
    
    return current_tick

# For each service in attack.EXPLOITS, run the corresponding exploit function on all teams 
# Submit the found flags in a batch at the end of the tick
def main():
    print("=== Sistema di attacco avviato ===")
    current_tick = _get_current_tick()

    while True:
        print(f"\n--- Tick {current_tick} ---")
        start_time = time.time()
        
        team_ids = _get_all_team_ids()
        if not team_ids:
            print("[WARN] Nessun team trovato, riprovo al prossimo tick")
            current_tick += 1
            time.sleep(TICK_SECONDS)
            continue

        print(f"[INFO] Team trovati: {team_ids}")

        for service_name, exploit_fn in attack.EXPLOITS:
            print(f"\n[SERVIZIO] {service_name}")
            flags = _run_exploit_on_all_teams(exploit_fn, team_ids, current_tick)
            print(f"  → Totale flag acquisite per {service_name}: {len(flags)}")

        # Mostra lo stato della cache
        print(f"\n[CACHE] Flag totali in cache: {len(flag_cache)}")
        
        # Ottiene e invia le flag consegnabili (pulisce automaticamente le scadute)
        submittable = _get_submittable_flags(current_tick)
        print(f"[SUBMIT] Flag consegnabili in questo tick: {len(submittable)}")
        
        if submittable:
            result = _submit_flags(current_tick)
            print(f"[SUBMIT] Risposta:\n{result}")
        else:
            print("[SUBMIT] Nessuna flag pronta per la consegna in questo tick")

        elapsed = time.time() - start_time
        print(f"[INFO] Tick completato in {elapsed:.2f}s")
        print(f"[INFO] Attendo {TICK_SECONDS}s per il prossimo tick...")
        
        current_tick += 1
        time.sleep(TICK_SECONDS - elapsed if elapsed < TICK_SECONDS else 0)


if __name__ == "__main__":    
    main()