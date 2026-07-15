### Definizione della funzione
Ad ogni exploit è fornito:
- Ip della macchina da attaccare
- Team id team da attaccare (non si sa mai)
- Flag_id del servizio e del tick relativi in quel momento (quindi l'exploit funziona per quel servizio in quel tick senza che voi dobbiate toccare nulla (spero)).

***
Nel dizionario di Flag_id bisogna prendere le varie informazioni necessarie per exploitare il servizio:

```json
{
  "foobar": {   # Nome del servizio da exploitare
    "1": {  # Team id
      "5" : {   # Tick
        "flag_id_description": "flag_id_service_foobar_team_1_round_5"  #Viene ritornato questo dizionario qui {"flag_id_description": "flag_id_service_foobar_team_x_round_y"}
      }
    },
    ...
  },
  ...
}
```

Bisogna estrarre dal dizionario il flag_id_service_foobar_team_x_round_y che corrisponde a "NOME_CUSTOM" nel template.

A questo punto scrivi il tuo attacco che ritorni una flag che dovrà essere salvata nella variabile "flag", a questo punto assicurarsi che la flag sia strippata e come stringa, quindi per sicurezza `str(flag).strip()`

IMPORTANTE usare il nome PRECISO del servizio dopo exploit_NOME_SERVIZIO, perchè Marco si fida e copierà quello, in caso fosse sbagliato non funzionerà un cazzo

Poi mandate a Marco perchè l'idea è che nessuno se lo esegua in locale a parte lui.
***
### IMPORTANTE PER NON FAR CRASHARE
Bisogna inserire un timeout per le varie operazioni che fanno richieste verso l'esterno, per esempio:
- `remote(HOST, PORT, timeout = 5)`
- `get("URL", timeout = 5)`

In questo modo se non si riesce a stabilire la connessione entro 5 secondo (inverosimile) significa che qualcosa non va e l'exploit per quella macchina in quel tick verrà saltato senza bloccare tutto il resto del sender.

***
È fornito un template per provare la funzione di exploit per il servizio desiderato direttamente sul NOP Team. In caso di successo basta copiare la singola funzione di exploit e mandarla a Marco.