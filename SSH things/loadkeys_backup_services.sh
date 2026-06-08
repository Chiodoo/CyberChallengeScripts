#!/bin/bash

BASE_DIR=$(dirname "$0")

CART_CHIAVI="$BASE_DIR/ssh_keys"
CART_BACKUP="$BASE_DIR/backup_root_remoto"
IP_SERVER="10.60.64.1"

# Copia le chiavi pubbliche sul server remoto
cat "$CART_CHIAVI"/*.pub | ssh root@"$IP_SERVER" '
    mkdir -p /root/.ssh
    cat >> /root/.ssh/authorized_keys
    sort -u -o /root/.ssh/authorized_keys /root/.ssh/authorized_keys
'

# Se l'aggiunta delle chiavi è andata a buon fine
if [ $? -eq 0 ]; then
    echo "Tutte le chiavi sono state aggiunte con successo."
    
    echo "Copia dei servizi"
    
    # Crea la cartella locale di backup se non esiste
    mkdir -p "$CART_BACKUP"
    

    scp -rp root@"$IP_SERVER":/root/* "$CART_BACKUP/"

    if [ $? -eq 0 ]; then
        echo "Copia completata con successo. Servizi salvati in: $CART_BACKUP"
    else
        echo "Errore durante la copia dei file tramite scp."
    fi
else
    echo "Errore durante l'aggiunta delle chiavi."
fi