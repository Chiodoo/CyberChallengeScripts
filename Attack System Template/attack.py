from pwn import *

# Riduciamo i log di pwntools per non intasare l'output multithread
context.log_level = 'error'


    
def exploit_Template(ip: str, team_id: int, flag_id_info: dict) -> list[str]:
    """
    Funzione di exploit template.
    Riceve l'IP, l'ID del team e un dizionario contenente le info delle flagId per l'iterazione corrente.
    """
    try:
        # Il sistema centrale ci ha passato il flag_id_info. Se è vuoto, il server
        # non ha generato flagId per questo team (es. macchina giù da tempo)
        if not flag_id_info:
            return []

        ctf_id = flag_id_info.get("NOME_CUSTOM")
        if not ctf_id:
            return []

        # Attacco vero e proprio
        # RICORDARSI DI METTERE UN TIMEOUT A QUALSIASI RICHIESTA VERSO L'ESTERNO SENNÒ CI FOTTETE TUTTO

        
        flag = None

        return [flag]

    except Exception as e:
        # Il blocco try-except è vitale. Se il team ha patchato o la porta è chiusa,
        # fail gracefully restituendo una lista vuota.
        return []

# Mappatura dei servizi. Aggiungi qui i futuri exploit.
EXPLOITS = [
    #("Template", exploit_Template),
]