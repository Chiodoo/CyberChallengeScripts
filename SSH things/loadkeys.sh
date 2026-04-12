#!/bin/bash

BASE_DIR=$(dirname "$0")

# Assegna la cartella delle chiavi basandosi su BASE_DIR
CART_CHIAVI="$BASE_DIR/ssh_keys"
IP_SERVER="10.60.64.1"

cat "$CART_CHIAVI"/*.pub | ssh root@"$IP_SERVER" '
    cat >> /root/.ssh/authorized_keys
    sort -u -o /root/.ssh/authorized_keys /root/.ssh/authorized_keys
'

if [ $? -eq 0 ]; then
    echo "✅ Fatto! Tutte le chiavi sono state aggiunte."
else
    echo "❌ Errore durante la copia."
fi