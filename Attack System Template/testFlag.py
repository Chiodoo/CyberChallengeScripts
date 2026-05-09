import requests

# --- CONFIGURAZIONE ---
TEAM_TOKEN = '904fa130adba8d8c862d3710f61ab7ac'
SUBMITTER_URL = "http://10.10.0.1:8080/flags"

# INSERISCI QUI LA SINGOLA FLAG DA TESTARE
FLAG_TO_TEST = "INSERISCI_QUI_LA_TUA_FLAG_CON_UGUALE_FINALE="
# ----------------------

def test_flag():
    headers = {
        'X-Team-Token': TEAM_TOKEN
    }
    
    # Il server si aspetta un array di stringhe
    payload = [FLAG_TO_TEST]
    
    try:
        response = requests.put(SUBMITTER_URL, json=payload, headers=headers, timeout=5)
        
        # Se il server restituisce 500, c'è un errore a monte (es. token invalido o gara finita)
        if response.status_code == 500:
            print(f"Errore 500 dal Server:\n{response.text}")
            return
            
        data = response.json()
        
        # Essendo una sola flag, leggiamo il primo elemento dell'array di risposta
        if len(data) > 0:
            result = data[0]
            print("=== RISULTATO FLAG ===")
            print(f"Stato:     {result.get('status')}")
            print(f"Messaggio: {result.get('msg')}")
            print("======================")
        else:
            print(f"Risposta anomala/vuota dal server:\n{response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"[!] Errore di connessione verso {SUBMITTER_URL}: {e}")

if __name__ == "__main__":
    test_flag()