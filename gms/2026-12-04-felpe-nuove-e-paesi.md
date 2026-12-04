# Good Message Studio — felpe nuove e Paesi nuovi (4 dicembre 2026)

## 1. Felpe nuove con messaggi di sostegno

Messaggi originali, scritti per noi (nessuna grafica copiata da altri brand):

| Messaggio sulla schiena | Perché funziona |
|---|---|
| You're doing better than you think | Rassicurante, si regala facilmente |
| One day at a time | Breve, si legge da lontano |
| It's okay to rest | Parla a chi è stanco, senza drammi |
| Still here. Still growing. | Positivo, adatto a chi ha passato un periodo difficile |
| Be gentle with yourself | Morbido, adatto a regalo |
| Small steps still count | Motivazionale, non giudicante |

Regole per testi, schede prodotto e post:
- Niente promesse sulla salute: mai "cura la depressione", "contro la depressione", "terapia". Va bene "a reminder to be kind to yourself" (un promemoria per essere gentili con sé stessi).
- Niente donazioni o beneficenza dichiarate.
- Le foto devono essere quelle del fornitore o le nostre: nessuna foto inventata o generata.

**Come si fanno (in CJ):**
1. CJ → Print on Demand → una felpa base (heavyweight, oversize, unisex).
2. Si carica il testo come grafica: scritta semplice, un solo colore, sulla schiena.
3. Si scelgono 3-4 colori, dalla S alla XXL.
4. Si collega a Shopify con il nome "<Messaggio> Hoodie", allo stesso prezzo delle altre felpe-messaggio (S$59-69).
5. Poi un Claude sistema la scheda (taglie, descrizione, tempi di consegna, collezione Hoodies).

## 2. Paesi dove vendere oltre a Singapore e Australia

| Paese | Perché | Cosa controllare prima |
|---|---|---|
| **Nuova Zelanda** | Vicina all'Australia, inglese, stesso tipo di cliente, CJ ci spedisce | Tasse locali (GST) solo sopra una certa soglia di vendite annue: verificarla |
| **Hong Kong** | Niente IVA e niente dazi sui vestiti, consegna veloce dalla Cina | Prezzi in HKD; molta concorrenza locale |
| **Malesia** | Vicina a Singapore, si parla inglese, CJ ci spedisce | Tassa sui pacchi piccoli sopra una soglia di vendite: verificarla |
| **Canada** | Inglese, buona spesa online | Tempi di consegna più lunghi; dazi |
| **Regno Unito** | Grande mercato in inglese | IVA dal primo ordine: serve registrarsi (sconsigliato per ora) |
| **Stati Uniti** | Mercato enorme | Dal 2025 niente esenzione per i pacchi piccoli: dazi su ogni pacco (sconsigliato per ora) |

**Ordine consigliato:** prima Nuova Zelanda, poi Hong Kong e Malesia.

**Cosa serve per aprire un Paese:**
- In Shopify: Markets → aggiungi il Paese (valuta locale) e Spedizioni → aggiungi la zona con tempi e prezzo.
- Questa zona la aggiunge il proprietario: per regola non modifichiamo il profilo di spedizione via API.
- In CJ: costo e tempi di CJPacket verso quel Paese, prima di promettere i tempi sul sito.
- Policy di rimborso e spedizione aggiornate con il nuovo Paese.

## 3. Social (fatto oggi, ramo `codex/social-cloud-backup`)

- **Pinterest:** ora usa i link fissi delle immagini nel repo, non più siti che le cancellano dopo un'ora.
- **GMS:** 3 post al giorno su Instagram, Facebook e YouTube (12:17, 17:17 e 20:17, ora di Singapore). Threads resta a 1 al giorno (Meta aveva rimosso 9 post come spam il 6-7 novembre), Pinterest a 2. SocialPerks e Sincronia restano a 2.
- **Threads:** alterna già un giorno testo e un giorno foto. Dopo 5 post per tipo tiene quello con più visualizzazioni. Il 30 novembre e il 2 dicembre sono usciti con foto.

## 4. Paesi aperti il 4 dicembre (fatto)

Su richiesta del proprietario ("fai tutto"; solo Paesi con regole semplici come Singapore e Australia):
- **Markets attivi:** New Zealand (NZD), Hong Kong (HKD), Malaysia (MYR), con valuta locale e prezzi arrotondati.
- **Zone di spedizione:** aggiunte al General profile solo come zone nuove. Le zone Singapore, Australia e Domestic non sono state toccate.
  - New Zealand: spedizione tracciata gratuita, 10–20 giorni lavorativi
  - Hong Kong: spedizione tracciata gratuita, 7–14 giorni lavorativi
  - Malaysia: spedizione tracciata gratuita, 8–16 giorni lavorativi
- **Prezzo di esempio** (Enjoy The Little Things, S$79): NZ$116, HK$487, RM261.
- **Da fare a mano** (servono permessi che l'API non ha): aggiungere i tre Paesi nelle policy di spedizione e di rimborso.
