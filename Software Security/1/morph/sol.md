# morph — write-up

Una challenge di reverse engineering: il binario ti chiede una password di 23 caratteri (la flag). Se la indovini ti stampa un messaggio di vittoria, sesbagli anche un solo carattere muore in silenzio.

**Flag:** `CCIT{itz_m0rph_34C3!!!}`

---

Il programma è formato da degli *stub*:

Uno *stub* è un pezzettino di codice macchina minuscolo e auto-contenuto che fa
un solo lavoretto. In questo binario ce ne sono **23**, lunghi **17 byte**
ciascuno, e ognuno ha un compito solo: controllare *un* carattere della tua
password e poi sbloccare lo stub successivo.

Non li trovi come funzioni nel disassemblato: vivono in un blob di dati (`src`,
757 byte) che il programma copia a runtime in una pagina di memoria scrivibile
ed eseguibile (`dest`, allocata con `mmap` e permessi `7` = Read|Write|eXec).

---

## 2. Il meccanismo, in un colpo d'occhio

```
   pagina RWX  (dest)  —  23 stub da 17 byte, copiati da src
   ┌────────────┐  XOR 17  ┌───────────┐  XOR 34  ┌───────────┐  XOR 51  ┌───────────┐
   │   stub 0   │ ───────▶ │  stub 1   │ ───────▶ │  stub 2   │ ───────▶ │  stub 3   │ ···
   │ (in chiaro)│          │ (cifrato) │          │ (cifrato) │          │ (cifrato) │
   └─────▲──────┘          └─────▲─────┘          └─────▲─────┘          └─────▲─────┘
         │ controlla             │                      │                      │
        'C'                     'C'                    'I'                    'T'
     argv[1][0]              argv[1][1]             argv[1][2]             argv[1][3]
```

Leggendo da sinistra: lo stub 0 è l'unico in chiaro nel file. Controlla il primo carattere e, se è corretto, **decifra con uno XOR** lo stub successivo. Quello ora leggibile controlla il secondo carattere e decifra il terzo, e così via.
È una catena di lucchetti: apri il primo, dentro trovi la chiave del secondo.

Il punto su cui bisogna concentrarsi **la chiave dello XOR**, perché lì sta tutto.

---

Come sono costruite le "schede" (`sub_8D0`)

All'avvio il programma costruisce un array di 24 "schede" (struct da 16 byte).
Ogni scheda descrive uno stub e porta con sé tre informazioni:

```c
qword_202020 = malloc(192);          // array di 24 puntatori (24 * 8)
for (i = 0; i <= 22; ++i) {          // 23 schede
    v3 = malloc(16);                 // una scheda da 16 byte
    *(QWORD*)v3 = 17*i + dest;        // [0..7] PUNTATORE al codice dello stub = dest + 17*i
    v3[8]       = 17*i;               // [8]    "chiave" = offset dello stub
    v3[9]       = i;                  // [9]    INDICE del carattere da controllare
    qword_202020[i] = v3;
}
qword_202020[23] = 0;                // terminatore NULL
```

I campi `[8]` e `[9]`: dicono allo stub *quale* carattere controllare e *con quale chiave* verrà decifrato. Sono incollati alla scheda, e
questo è il motivo per cui mescolarli non serve a niente.

---


L'input viene passato come **argomento da riga di comando**. La validazione avviene in tre punti distinti:

```c
if (argc != 2)              exit(1);   // (1) serve esattamente un argomento
if (strlen(argv[1]) != 23)  exit(1);   // (2) lunghezza esatta = 23

sub_987();                             // mescola l'ordine delle schede

for (i = 0; i <= 22; ++i) {
    v6 = array[i];                     // scheda corrente
    v7 = array[i+1];                   // scheda successiva
    stub(&argv[1][ v6->index ],        // arg1: indirizzo del TUO carattere
         v7->code_ptr,                 // arg2: puntatore allo stub successivo
         v7->key);                     // arg3: la chiave dello stub successivo (= 17*i)
}
```

La **validazione vera,carattere per carattere, è dentro gli stub**. Nota che a ogni stub vengono passati anche il puntatore e la chiave dello stub *successivo*: sono gli ingredienti che gli servono per decifrare il prossimo anello.

---

Ci sta un mescolamento di depistaggio:

```c
srand(time(0));
for (i = 0; i <= 255; ++i) {
    v2 = rand() % 22 + 1;   // 1..22  (mai 0)
    v3 = rand() % 22 + 1;   // 1..22  (mai 0)
    swap(array[v2], array[v3]);
}
```

Questo mescola 256 volte l'ordine delle schede (solo gli indici 1..22, lo 0 resta fermo). Sembra che il programma cambi comportamento a ogni avvio, ma è
**fake**: ogni scheda si porta dietro il proprio indice (campo `[9]`)
e la propria chiave (campo `[8]`). Quindi, qualunque sia l'ordine di chiamata, lo stub "del carattere 5" controlla sempre il carattere 5 e viene decifrato sempre con la chiave `17*5` (17*indice). Rimescolare non cambia.

---
Cosa c'è *dentro* uno stub:

Il disassemblato non te lo mostra (è dati), ma decifrando i byte si ricostruisce (grande Claudio) che ogni stub fa questo, più un "gestore di successo" condiviso in coda:

```asm
; --- stub i ---
mov al, [rdi]        ; al = argv[1][i]   (rdi = arg1 = &argv[1][i])
cmp al, COSTANTE     ; <-- LA VALIDAZIONE VERA del carattere i-esimo
jne  FAIL            ; sbagliato -> exit(1)
jmp  SUCCESS

; --- SUCCESS (condiviso) ---
pop rax              ; rax = arg3 = chiave dello stub successivo (= 17*i)
pop rdi              ; rdi = arg2 = puntatore allo stub successivo
ripeti 17 volte:
    [rdi] ^= al      ; al = byte basso di rax = LA CHIAVE -> decifra 17 byte
ret
```

Ed eccolo, il colpo di scena: dopo `pop rax`, il registro `al` non contiene più
il nostro carattere, ma la **chiave del prossimo stub**, cioè il suo offset `17*i`.
È con *quello* che decifra — non con la tua password.

---

Visto che la chiave non dipende dall'input, non bisogna neanche eseguire niente: si legge il
blob `src` dal binario e decifra ogni stub con la sua chiave `(17*i) & 0xff`. La costante del `cmp` sta sempre al **byte +5** di ogni stub decifrato (il prologo è fisso: `56 52 8a 07 3c <costante> ...`). Mettendo in fila le 23 costanti esce la flag. Lo script `solve_morph.py` (grande Claudio) fa esattamente questo.

```text
stub  0  key=0x00  -> 'C'        stub 12  key=0xcc  -> 'p'
stub  1  key=0x11  -> 'C'        stub 13  key=0xdd  -> 'h'
stub  2  key=0x22  -> 'I'        stub 14  key=0xee  -> '_'
stub  3  key=0x33  -> 'T'        stub 15  key=0xff  -> '3'
stub  4  key=0x44  -> '{'        stub 16  key=0x10  -> '4'
stub  5  key=0x55  -> 'i'        stub 17  key=0x21  -> 'C'
stub  6  key=0x66  -> 't'        stub 18  key=0x32  -> '3'
stub  7  key=0x77  -> 'z'        stub 19  key=0x43  -> '!'
stub  8  key=0x88  -> '_'        stub 20  key=0x54  -> '!'
stub  9  key=0x99  -> 'm'        stub 21  key=0x65  -> '!'
stub 10  key=0xaa  -> '0'        stub 22  key=0x76  -> '}'
stub 11  key=0xbb  -> 'r'
```

Verifica finale:

```console
$ ./morph 'CCIT{itz_m0rph_34C3!!!}'
What are you waiting for, go submit that flag!
```

---

Come si legge src con pie attivo

Il binario è PIE, quindi a runtime la base di caricamento è casuale. Ma dentro il file ELF gli **indirizzi relativi alla base (RVA)** e gli offset sono fissi, e tutti gli strumenti statici (`objdump`, `readelf`, `pwn.ELF().read()`) lavorano in questo spazio "base = 0". Perciò `0xc78` non è un indirizzo di runtime: è l'RVA del blob, e non mi serve la base reale, perché i byte del blob sono gli stessi ovunque venga caricato (gli offset).

Per trovare quell'RVA ho seguito la catena da `main`. La `memcpy` prende `src`
da una variabile globale, non da una costante:

```asm
mov rcx, [rip+0x20154f]   ; -> RVA 0x202010 (in .data): qui c'è un PUNTATORE
call memcpy
```

Sotto PIE un puntatore non può contenere un indirizzo assoluto fisso, quindi il
linker emette una rilocazione che dice al loader "all'avvio scrivi qui
`base + 0xc78`". La si legge con `readelf -r`:

```text
000000202010  ...  R_X86_64_RELATIVE  c78
```

Quel `c78` è l'addendo della rilocazione = l'RVA del blob (lo confermano anche i
byte grezzi a `0x202010`: `78 0c 00 00 00 00 00 00` = `0xc78`, little-endian). A
quel punto `e.read(0xc78, 0x2f5)` legge i 757 byte dal file, e pwntools traduce
da solo l'RVA in offset di file.