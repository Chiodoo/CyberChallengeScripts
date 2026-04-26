#!/bin/bash

DECFOLDER='messages_decrypted'
ENCFOLDER='messages'

# Check if the users file has been provided.
if [[ "${#}" -ne 1 ]]; then
    echo '[!] Missing users file!'
    echo '[*] Usage: ./decrypt.sh PATH_USERS_FILE'
    exit 1
fi

# Create the directory where to store the encrypted messages if it doesn't exist
[ -d "${DECFOLDER}" ] || mkdir "${DECFOLDER}"

# Encrypt a slightly different message for each user that contains the flag
for user in $(cat $1); do
    openssl pkeyutl -decrypt -in "${ENCFOLDER}/${user}.enc" -inkey "privkeys/${user}.pem" -out "${DECFOLDER}/${user}.txt"
done