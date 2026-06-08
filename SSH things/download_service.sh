#!/bin/bash

# Variabili
IP_SERVER="10.60.64.1"
CART_BACKUP="$BASE_DIR/backup_root_remoto"

echo "Creo cartella"
mkdir -p "$DEST_LOCALE"

echo "Copia servizi"

# Sostituire con i percorsi reali dei servizi
scp -r root@"$IP_SERVER":/root/servizio_1 \
       root@"$IP_SERVER":/root/servizio_2 \
       root@"$IP_SERVER":/root/servizio_3 \
       root@"$IP_SERVER":/root/servizio_4 \
       "$DEST_LOCALE"/

if [ $? -eq 0 ]; then
    echo "Copia completata! Servizi salvati in: $DEST_LOCALE"
else
    echo "Si è verificato un errore durante il download con scp."
fi