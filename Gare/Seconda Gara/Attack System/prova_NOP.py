import requests
from pwn import *

# Riduciamo i log di pwntools per non intasare l'output
context.log_level = 'error'

# ==========================================
# CONFIGURAZIONE TEST (DA MODIFICARE)
# ==========================================
SERVICE_NAME = "Template" # <-- INSERIRE IL NOME ESATTO DEL SERVIZIO
EXPLOIT_FUNC_NAME = "exploit_Template" 

NOP_TEAM_ID = 0
NOP_IP = "10.60.0.1"
FLAG_IDS_URL = "http://10.10.0.1:8081/flagIds"


# ==========================================
# INCOLLARE QUI LA FUNZIONE DA TESTARE
# ==========================================
def exploit_Template(ip: str, team_id: int, flag_id_info: dict) -> list[str]:
    """
    Sostituisci il nome 'exploit_Template' con il nome reale (es. exploit_TiCCket).
    Questa è la funzione che andrà poi incollata in attack.py!
    """
    try:
        # 1. Controllo di sicurezza
        if not flag_id_info:
            print("  [-] [Test] flag_id_info è vuoto!")
            return []

        # 2. Estrazione parametri custom dal JSON
        target_param = flag_id_info.get("CHIAVE_CUSTOM_GAMESERVER")
        if not target_param:
            print(f"  [-] [Test] Parametro custom non trovato in: {flag_id_info}")
            return []

        # 3. ATTACCO (RICORDA IL TIMEOUT!!)
        # Esempio: io = remote(ip, PORTA, timeout=3)
        # Esempio: r = requests.get(url, timeout=3)
        
        # --- INIZIO LOGICA CUSTOM ---
        
        flag = None # Trova la vera flag
        
        # --- FINE LOGICA CUSTOM ---

        return [flag]

    except Exception as e:
        # Fail gracefully per non far crashare il main thread
        print(f"  [!] [Test] Eccezione catturata nell'exploit: {e}")
        return []


# ==========================================
# RUNNER PER IL TEST SUL NOP TEAM (NON TOCCARE)
# ==========================================
def run_nop_test():
    print(f"[*] Avvio test per il servizio: '{SERVICE_NAME}' contro il NOP Team ({NOP_IP})")
    print(f"[*] Fetching global flagIds dal Gameserver ({FLAG_IDS_URL})...")
    
    try:
        resp = requests.get(FLAG_IDS_URL, timeout=5)
        resp.raise_for_status()
        global_flagids = resp.json()
    except Exception as e:
        print(f"[!] ERRORE: Impossibile contattare il gameserver: {e}")
        return

    # Navigazione sicura del JSON per il NOP team
    team_data = global_flagids.get(SERVICE_NAME, {}).get(str(NOP_TEAM_ID), {})
    
    if not team_data:
        print(f"[!] FALLITO: Nessuna flagId trovata per il NOP Team sul servizio '{SERVICE_NAME}'.")
        print("    Assicurati che il nome del servizio sia corretto e che il NOP Team sia up.")
        return
        
    # Prendi l'ultimo tick disponibile
    latest_tick = max(map(int, team_data.keys()))
    flag_id_info = team_data[str(latest_tick)]
    
    print(f"[*] Tick più recente trovato: {latest_tick}")
    print(f"[*] JSON flag_id_info estratto: {flag_id_info}")
    print(f"[*] Lancio la funzione di exploit...")
    print("-" * 40)
    
    # ESECUZIONE DELLA FUNZIONE
    flags = exploit_Template(NOP_IP, NOP_TEAM_ID, flag_id_info)
    
    print("-" * 40)
    if flags:
        print(f"\n[+] SUCCESS! L'exploit ha recuperato queste flag:")
        for f in flags:
            print(f"    -> {f}")
        print("\n[🚀] L'EXPLOIT È PRONTO! Rinomina la funzione e mandala a chi gestisce attack.py!")
    else:
        print("\n[-] FAIL. Nessuna flag restituita. Controlla la logica dell'exploit o i log.")

if __name__ == "__main__":
    run_nop_test()