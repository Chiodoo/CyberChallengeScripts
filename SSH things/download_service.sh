#!/bin/bash

# Variabili
IP_SERVER="10.60.64.1"
DEST_LOCALE="/home/chiodo/Servizi"

echo "🔄 Creazione della cartella locale (se non esiste)..."
mkdir -p "$DEST_LOCALE"

echo "⬇️ Avvio del download dei servizi tramite SCP..."

# Sostituisci /servizio_1, /servizio_2 ecc. con i percorsi reali delle tue cartelle
scp -r root@"$IP_SERVER":/root/servizio_1 \
       root@"$IP_SERVER":/root/servizio_2 \
       root@"$IP_SERVER":/root/servizio_3 \
       root@"$IP_SERVER":/root/servizio_4 \
       "$DEST_LOCALE"/

if [ $? -eq 0 ]; then
    echo "✅ Copia completata! I tuoi servizi sono salvati in $DEST_LOCALE"
else
    echo "❌ Si è verificato un errore durante il download con scp."
fi