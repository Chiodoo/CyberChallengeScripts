#!/bin/bash

# Controllo inserimento parametri 
if [ "$#" -lt 3 ]; then
    echo "Errore: Mancano dei parametri!"
    echo "Uso: ./ssh_host.sh <Scorciatoia> <IP_o_Dominio> <Utente> [Porta]"
    echo "Esempio: ./ssh_host.sh lavoro 192.168.1.50 mario"
    echo "Esempio con porta: ./ssh_host.sh server_strano 10.0.0.5 admin 2222"
    exit 1
fi

# Parametri passati
ALIAS=$1
IP=$2
UTENTE=$3
PORTA=${4:-22} # Se il quarto parametro viene omesso scrivo 22 (porta standard di ssh)

CONFIG_FILE="$HOME/.ssh/config"

# Creo la cartella in caso non esista
mkdir -p "$HOME/.ssh"
chmod 700 "$HOME/.ssh"

# Scrivo in coda al file per aggiungere N host a piacimento in futuro
echo "" >> "$CONFIG_FILE" # Riga vuota
echo "Host $ALIAS" >> "$CONFIG_FILE"
echo "    HostName $IP" >> "$CONFIG_FILE"
echo "    User $UTENTE" >> "$CONFIG_FILE"
echo "    Port $PORTA" >> "$CONFIG_FILE"

# Permessi
chmod 600 "$CONFIG_FILE"

echo "Aggiunto il server '$ALIAS' (IP: $IP, Utente: $UTENTE, Porta: $PORTA) agli host conosciuti."