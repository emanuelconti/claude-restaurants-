# Inventario canali, 10 dicembre 2026

Stato: riconciliazione in corso. Non è una dichiarazione di copertura completa. Fonte live: Metricool getbrandsettings, getScheduledPosts e analytics (letture 10 dicembre). Fonte cloud: emanuelconti/claude-restaurants-, codex/social-cloud-backup, health.json, state.json, performance/{sp,sin,gms}.{json,md}, publisher e regole condivise. LinkedIn: screenshot del proprietario del 10 dicembre.

| Brand | Canale e identità | Evidenza e accesso | Ultima attività osservata / coda | Metriche e problemi |
|---|---|---|---|---|
| SocialPerks | Instagram @socialperks.es, https://www.instagram.com/socialperks.es/ | Identità nello snapshot cloud, non collegata al Metricool accessibile | Ricevuta Reel 10 dicembre DgxXSW1iGaA; inventario 10–12 dicembre, 2 elementi/giorno | Likes/commenti; views/reach/saves/shares null: errore API #10 permesso mancante |
| SocialPerks | LinkedIn https://www.linkedin.com/company/socialperks/ | Pagina e logo verificati nello screenshot del proprietario; permessi di amministrazione non verificati con un connector | Post Nicky Lai 10 dicembre e Arttu Raunio 9 dicembre, screenshot; coda non accessibile | 516 follower nello screenshot, non lettura analytics live |
| Sincronia | Instagram @sincronia.live, https://www.instagram.com/sincronia.live/ | Identità nello snapshot cloud; accesso publisher da ricontrollare: TASKS_LIVE segnala fallimenti del controllo identità il 10 dicembre | Snapshot: 9 dicembre, How to collect customer evidence before you pitch; inventario 10–12 dicembre | Likes/commenti; insights non raccolti. health senza paused_channels non dimostra accesso valido |
| GMS | Instagram @goodmessage_studio, https://www.instagram.com/goodmessage_studio/ | Confermato live da Metricool, brandId 8284349; avatar URL disponibile, qualità visiva non ancora verificata | Ultimo snapshot 8 dicembre; nessuna coda cloud dal 10; coda Metricool vuota 10 dicembre–10 gennaio | Metricool restituisce views distinte feed/Reels; snapshot cloud incompleto per insights |
| GMS | Facebook Page Good Message Studio, https://www.facebook.com/1429179606036501 | ID nelle ricevute e nome controllato dal publisher; non collegata al Metricool accessibile | Ultimo snapshot 8 dicembre, Leave a little room in your evening; coda cloud vuota | Storico disponibile; engagement non disponibile col grant attuale |
| GMS | YouTube Good Message Studio, https://www.youtube.com/channel/UCsQQkWC_XVXr4_axBT-KZNA | ID esatto controllato dal publisher; handle @goodmessage_studio documentato nel precedente audit | Ultimo snapshot Short pubblico 8 dicembre wUZo0C4wftI; coda cloud vuota | Views/likes/commenti e visibilità pubblica raccolti |
| GMS | Threads @goodmessage_studio, https://www.threads.com/@goodmessage_studio | Identità controllata dal publisher e permalink nello snapshot | Ultimo snapshot 8 dicembre DgsBb2ZmsJ1; coda cloud vuota | Likes/replies/reposts/quotes; regole storiche contrastanti su cap e formato da riconciliare prima di modificare |
| GMS | Pinterest @lpstylehub, https://www.pinterest.com/lpstylehub/ | Identità attesa esplicita nel publisher; board GMS, account condiviso non rinominare | Pubblicazione documentata, ultima ricevuta da estrarre; coda cloud vuota | Permessi attuali, board URL e analytics ancora da verificare |
| GMS | TikTok, handle non verificato | Solo implementazione trovata; disattivata per default e subordinata ad autorizzazione/app audit | Nessuna pubblicazione confermata | Non dichiarare attivo o collegato; non attivare |
| Voyat / RunOrFit | Profili ancora da riconciliare | Progetti sospesi per istruzione del proprietario | Restano sospesi | Nessuna riattivazione |

## Metricool GMS: dati disponibili

Periodo 3–9 dicembre, fuso Europe/Paris: 20 follower nei punti restituiti; views Reel 192,14,49,40,42,4 rispettivamente dal 3 all'8 dicembre; views feed 34,6,21 nei giorni 3,4,8. Sono valori restituiti per giorno/formato, non risultati attribuibili a un singolo contenuto e non conversioni. Giorni/campi null restano indisponibili, non zero. Questi dati non sono ancora integrati nel processo cloud di apprendimento.

## Riconciliazioni aperte

- Bio, avatar effettivo, link e CTA di ciascun profilo: non ancora letti integralmente. Il campo description vuoto di Metricool non è prova di bio Instagram vuota.
- LinkedIn, Facebook, YouTube, TikTok e Pinterest di SocialPerks/Sincronia e LinkedIn GMS: assenza dal connector non equivale a inesistenza. Cercare fonti, browser autorizzato e routine prima di chiudere la copertura.
- Confrontare routine Claude reali, automazioni Codex e GitHub Actions. README/runbook conservano istruzioni obsolete da 8 post/giorno; SOCIAL_MARKET_RULES contiene override successivi e conflitti. Non aumentare cap basandosi sul README.
- GMS: zero contenuti approvati dal 10 dicembre. Rifornire solo dopo controllo dell'editor responsabile e QA reale; non ripubblicare vecchi asset per riempire il vuoto.
- SP: correggere accesso insights senza trattare null come zero o attivare permessi non approvati. Sincronia: ricontrollare identità attuale senza allentare la guardia.
- Controllare in ordine date/override il limite GMS (2 vs 3) e Threads (1 vs 3) prima di intervenire.

## Modifiche pubbliche

Nessun post, bio, avatar di profilo, collegamento o CTA pubblicato/modificato durante questo inventario. Nessun progetto sospeso riattivato. Eventuali nuovi cambiamenti pubblici non già autorizzati vanno presentati separatamente al proprietario.

## Richiesta urgente aggiunta: mappa ambassador

Il proprietario ha fornito i ritratti e gli annunci di Nicky Lai (UCL, Londra) e Arttu Raunio (NHH, Bergen), chiedendo aggiunta immediata alla mappa. PR https://github.com/emanuelconti/socialperks/pull/698. Foto originali conservate; inquadratura solo CSS, biografie brevi nelle otto lingue. Nessun codice referral o condizione commerciale creati. Verifica locale a 1440/390 px: ritratti caricati e selezione delle due città funzionante. PR integrata nel commit 71d5349996959f7a82fc06daf60f907fa5c87a18; deployment pubblico confermato l’11 dicembre: Vercel success, nomi presenti nell’HTML pubblico, entrambe le immagini originali HTTP 200. CI web e mobile superata.

## Verifica aggiornata, 11 dicembre 2026

- Mappa ambassador: pubblicata e verificata come sopra. Il controllo responsive resta quello locale a 1440/390 px; non equivale a prova su un iPhone fisico.
- GitHub Actions social, run 48725431982 (06:04 UTC, 07:04 Europe/Paris): fallito. SocialPerks supera il controllo identità, con zero post registrati oggi in quel momento; non è una conferma di invio successivo. Sincronia fallisce `Instagram account check failed`. Tutti e cinque i canali GMS falliscono perché la coda approvata non contiene contenuti per la data del mercato.
- health.json dell’11 dicembre: SocialPerks e Sincronia hanno due giorni di inventario, GMS zero. Inventario disponibile non significa pubblicazione riuscita.
- Coordinamento Claude: heartbeat marketing-manager aggiornato alle 06:02 UTC dell’11 dicembre, dichiara controlli soltanto e zero invii. Il riferimento a ripartenza come responsabile invii non dimostra invii odierni: l’heartbeat ripartenza letto è del 7 dicembre. Altri heartbeat letti risultano del 1–7 dicembre. Non è stato eseguito un secondo publisher né duplicato outreach.
- Restano da verificare gli invii email odierni nella posta inviata e gli esiti di consegna. Nessun numero di invii o consegne dell’11 dicembre viene dichiarato sulla base dei soli heartbeat.
