#!/bin/bash

IP_SERVER="10.60.64.1"
DEST_LOCALE="/home/chiodo/Servizi"

echo "🔄 Creazione della cartella locale (se non esiste)..."
mkdir -p "$DEST_LOCALE"

echo "📦 Avvio del backup dei servizi Docker tramite Tar su SSH..."

# Sostituisci i nomi delle cartelle alla fine del comando ssh
# Il parametro -z comprime i file al volo, rendendo il download più veloce
ssh root@"$IP_SERVER" 'tar czpf - -C / servizio_1 servizio_2 servizio_3' | tar xzpf - -C "$DEST_LOCALE"

if [ $? -eq 0 ]; then
    echo "✅ Backup completato! I servizi sono in $DEST_LOCALE con permessi preservati."
else
    echo "❌ Errore durante il backup."
fi