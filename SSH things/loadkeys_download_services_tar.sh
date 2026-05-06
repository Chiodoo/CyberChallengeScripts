#!/bin/bash

BASE_DIR=$(dirname "$0")
CART_CHIAVI="$BASE_DIR/ssh_keys"
IP_SERVER="10.60.64.1"
DEST_LOCALE="/home/chiodo/Servizi"

cat "$CART_CHIAVI"/*.pub | ssh root@"$IP_SERVER" '
    cat >> /root/.ssh/authorized_keys
    sort -u -o /root/.ssh/authorized_keys /root/.ssh/authorized_keys
'

if [ $? -eq 0 ]; then
    echo "✅ Chiavi aggiunte."
    mkdir -p "$DEST_LOCALE"
    
    echo "🔄 Avvio download di '/' (esclusi file di sistema) tramite tar su SSH..."
    
    # Esegue tar sul server e lo estrae in locale
    ssh root@"$IP_SERVER" 'tar cf - --exclude=dev --exclude=proc --exclude=sys --exclude=tmp --exclude=run -C / .' | tar xf - -C "$DEST_LOCALE"

    if [ $? -eq 0 ]; then
        echo "✅ Download completato in $DEST_LOCALE"
    else
        echo "❌ Errore durante il download."
    fi
else
    echo "❌ Errore con le chiavi."
fi