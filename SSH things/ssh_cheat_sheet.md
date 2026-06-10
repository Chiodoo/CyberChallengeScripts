# Accesso
Connettersi in remoto ad un host:<br>
`ssh user@ip_address`<br>
- Esempio: `ssh mario@192.168.1.50`
***
Connettersi in remoto ad un host remoto su una porta diversa dalla 22:<br>
`ssh -p port user@ip_address`<br>
- Esempio: `ssh -p 2222 mario@192.168.1.50`
***
Per uscire dall'host remoto e tornare al tuo pc:<br>
`exit`
***
# Trasferimento file
Copiare un file DAL tuo pc all'host remoto:<br>
`scp file_da_copiare user@ip_address:/destination/path/`<br>
- Esempio: `scp file_da_copiare.txt mario@192.168.1.50:/home/mario/documenti/`
***
Copiare un file dall'host remoto:<br>
`scp user@ip_address:/percorso/del/file_da_copiare /dove/voglio/copiarlo/in/locale/`<br>
- Esempio: `scp mario:192.168.1.50:/home/mario/documenti/flag.txt ./`

`./` dice di copiarlo nella cartella dove mi trovo ora, sennò sostituire con il percorso che si vuole.
***
Per copiare l'intera cartella basta aggiungere `-r`:<br>
Esempio: `scp -r cartella_da_copiare/ user@ip_addr:/percorso/destinazione/`
***
# Accessi semplificati
Per semplificare l'accesso a tutti ho fatto un piccolo script `ssh_host.sh` che deve essere usato nel seguente modo:<br>
`./ssh_host.sh <Scorciatoia> <IP_o_Dominio> <Utente> [Porta]`<br>
- Esempio `./ssh_host.sh lavoro 192.168.1.50 mario`<br>

In modo che la prossima volta, per conettersi allo stesso host remoto non bisogna scrivere `ssh utente@ip` ma semplicemente `ssh Scorciatoia` o come nell'esempio `ssh lavoro`.<br>
A questo punto si può usare tale scorciatoia anche per le operazioni di copia dei file.
***
# Generazione chiavi 
Su ambiente linux fate `ssh-keygen` (se non lo avete già fatto per qualsiasi motivo), vi genererà una chiave pubblica situata in `~/.ssh/id_ed25519.pub` avrò bisogno solo di quella per darvi accesso in futuro alle vm.<br>
Ora dalla macchina linux da cui avete generato la chiave potrete accedere liberamente alle vm con `ssh utente@ip` oppure `ssh scorciatoia` (come visto prima) una volta configurate lato loro (non dovete pensarci voi).
***
# Local Port Forwarding
Per creare un tunnel tra il nostro pc e la macchina remota possiamo usare:<br>
`ssh -L [porta_locale]:[host_destinazione]:[porta_remota] [utente]@[server_ssh]`<br>
Dove<br>
- `[porta_locale]`: La porta che vuoi aprire sul tuo PC (es `8080`).
- `[host_destinazione]`: L'indirizzo in cui gira il servizio, dal punto di vista del server SSH. Se il servizio si trova sullo stesso server a cui ti stai collegando in SSH, usa `localhost` o `127.0.0.1`.
- `[porta_remota]`: La porta su cui il servizio è atualmente in ascolto sul server remoto (es. `3306` per un db, o `80` per un sito web).
- `[utente]@[server_ssh]`: Le credenziali per accedere al server tramite SSH.<br>
Per esempio se volessi connettermi alla porta remota `3306` sulla machina `192.168.1.50` e esporla sulla porta `8080` del mio pc dovrei fare:<br>
`ssh -L 8080:localhost:3306 mario@192.168.1.50`