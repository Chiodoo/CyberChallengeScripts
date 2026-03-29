Quando setto il text viene salvato nella struttura: 
`struct billboard {
    char text[256];
    char devmode;
};`

Quindi scrivendo esattamente 256 byte (caratteri), il 257-esimo basta settarlo diverso da 0 in modo che viene salvato in devmode, e poi sul controllo `devmode` passa e ci restituisce la shell.
Siamo fortunati perchè più byte non danneggiano il programma, sennò avremmo dovuto tener conto del terminatore di stringa aggiuntivo dopo l'input che sovrascriveva il byte successivo.