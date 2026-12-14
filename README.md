# Abruzzo Off-Grid

Il sito di [Abruzzo Off-Grid](https://olografix.org/progetti/abruzzo-off-grid/), il progetto di Metro Olografix per le comunicazioni off-grid in Abruzzo. Racconta la rete Reticulum che stiamo costruendo: in che stato è, come ci si collega, quali nodi sono accesi, che hardware usiamo, gli strumenti che abbiamo scritto (BitchR, Cairn, Bothy, Mesh Planner) e come dare una mano.

È un sito statico generato con [Hugo](https://gohugo.io/). Font, immagini e script stanno tutti qui dentro, quindi chi lo visita non fa richieste a terzi.

## Lavorare in locale

Serve Hugo 0.165.0 o successivo, nell'edizione extended: il sito converte le immagini in WebP, e prima della 0.170.0 solo quella edizione lo sa fare. La versione usata in CI è scritta in `.github/workflows/hugo.yml`.

```sh
hugo server            # anteprima su http://localhost:1313, si aggiorna da sola
hugo --gc --minify     # build di produzione in public/
```

## Aggiornare il sito

Quello che cambia nel tempo sta nei file di `data/`, e per aggiornarlo non serve toccare i template.

### Cambia lo stato della rete

Il file è `data/rete.yaml`. Da lì leggono la home, la guida "Collegarsi" e il disegno in apertura. Dopo ogni controllo conviene aggiornare anche `aggiornato`, la data che il sito mostra sotto lo stato.

### Apre l'hub TCP

In `data/rete.yaml`, sotto `tcp`, si scrivono `host` e `porta` e si mette `stato: attivo`. La guida mostra allora il blocco `TCPClientInterface` pronto da copiare, e nel disegno la linea tratteggiata sotto la montagna diventa piena. Se l'interfaccia usa IFAC si compilano anche `ifac_nome` e `ifac_passphrase`. Finiscono in chiaro sul sito, quindi vanno scritti solo se sono pensati per essere pubblici.

### Si accende un nodo

Si aggiunge una voce a `data/nodi.yaml`. Sono obbligatori solo `luogo` e `stato`; nome, hardware, quota e data di accensione compaiono quando ci sono. Per i nodi ospitati da privati il luogo resta una zona, mai un indirizzo.

### Arriva una scheda nuova

Si aggiunge a `data/hardware.yaml`. Con il campo `disponibili` il sito dice anche quante ne abbiamo da prestare o da installare.

### Esce una versione di uno strumento

Versione e data stanno in `data/strumenti.yaml`, tra i `fatti`. Il sito non le legge da GitHub, quindi vanno aggiornate a mano a ogni rilascio.

Cairn ha i pulsanti spenti (`links: []`) perché il suo repository è ancora privato. Quando diventa pubblico si riattivano seguendo il commento che sta in quel punto del file.

## Dove stanno le cose

| Percorso | Contenuto |
| --- | --- |
| `content/it/_index.md` | I testi della home: la frase d'apertura, le domande di "Come funziona" e le frasi che introducono le altre sezioni. |
| `content/it/collegarsi.md` | La guida per collegarsi. Parametri, blocchi di configurazione, TCP e stanze sono shortcode che leggono `data/rete.yaml`. |
| `data/` | `rete.yaml`, `nodi.yaml`, `hardware.yaml`, `strumenti.yaml`, `sedi.yaml`. Ogni file spiega i propri campi in testa. |
| `i18n/it.toml` | Le parole dell'interfaccia: testata, etichette, stati, i testi brevi di "Partecipa". |
| `hugo.toml` | Configurazione, voci della testata, indirizzi di olografix.org, della knowledge base e di Mesh Planner. |
| `layouts/home.html` | La home, una sezione per ogni partial di `layouts/_partials/home/`. Prima la parte per tutti, poi quella per chi ha già una radio. |
| `layouts/_partials/home/apertura.html` | L'apertura della home: titolo, frase, disegno e legenda. |
| `layouts/guida.html`, `page.html` | La guida e le pagine di testo semplici. |
| `layouts/_shortcodes/` | `parametri-lora`, `config-lora`, `tcp`, `stanze`. |
| `assets/css/main.css` | Tutto lo stile. In testa ci sono le regole da tenere quando si aggiunge qualcosa. |
| `assets/img/` | Le immagini, che Hugo riduce e converte in WebP. Illustrazioni e schermate vengono dai repository degli strumenti, la foto del nodo da olografix.org. |
| `static/` | File copiati così come sono: font IBM Plex, logo MX, favicon, `og.jpg`. |
| `layouts/og.html`, `content/it/og.md` | La pagina da cui nasce l'anteprima per i social. È una bozza e non viene pubblicata. |
| `layouts/_partials/disegno.html` | Il disegno della rete, usato dalla home e dall'anteprima. I punti del profilo e la posizione dei nodi sono spiegati lì. |
| `scripts/og.sh` | Rigenera `static/og.jpg`, l'anteprima per i social. |
| `scripts/bitchr-logo.py` | Rigenera `assets/img/bitchr-logo.svg`, il logo ANSI nella tavola di BitchR. |

## A chi parla

La home è in due tempi. La prima metà è per chi non sa niente di radio: che cos'è la rete, dov'è accesa, come partecipare. Lì non compaiono sigle senza spiegazione, e i nomi dicono che cosa si può fare ("Via radio", "Via Internet", "Chat") invece di come si chiama il protocollo. La seconda metà, da "Collegarsi" in giù, è per chi ha già una radio e sa usare un terminale: parametri, hardware, strumenti.

Quando si aggiunge un testo alla prima metà conviene rileggerlo pensando a una persona che non ha mai sentito "LoRa" o "nodo": un termine tecnico si spiega la prima volta che compare.

## Design

Il sito sta nella famiglia di [olografix.org](https://olografix.org/) e ne segue il `DESIGN.md`: fondo nero, IBM Plex Sans, IBM Plex Mono solo per il testo che una macchina scrive o legge, angoli vivi, nessuna ombra. Rosso e verde sono luci di stato e mai colori di marca. Qui lo stato è il contenuto, quindi ogni mezzo e ogni nodo ha il suo LED, sempre accompagnato dal testo.

Di suo il sito ha due cose. La prima è il disegno in apertura, una sezione schematica dell'Abruzzo da L'Aquila all'Adriatico con i nodi accesi e il collegamento TCP sotto terra. La seconda sono le tavole degli strumenti: ogni strumento compare sul fondo della propria identità, il nero per BitchR e Mesh Planner e la carta delle illustrazioni a penna per Cairn e Bothy. Il logo MX si usa così com'è, senza ridisegnarlo e senza scrivergli accanto il nome.

## Il logo ANSI di BitchR

Nella tavola di BitchR c'è uno dei logo di BitchX che BitchR mostra all'avvio. È un SVG in cui ogni cella del file `.ans` diventa un rettangolo, così il disegno è uguale su ogni sistema e si ridimensiona con la pagina. Per cambiarlo si rilancia lo script con il repository di BitchR e il nome di un altro logo:

```sh
python3 scripts/bitchr-logo.py ../bitchr lutkax > assets/img/bitchr-logo.svg
```

Lo script legge il file con il codice di BitchR, che ha bisogno di `prompt_toolkit`. I logo restano sotto la licenza BSD di BitchX: l'SVG ne riporta la nota di copyright, e il testo completo è in `bitchr/logos/CREDITS.md` nel repository di BitchR.

## Lingue

Oggi il sito è solo in italiano, ma è costruito come moca.camp: i contenuti stanno in `content/it/` e le parole dell'interfaccia in `i18n/it.toml`. Per aggiungere l'inglese servono una lingua in più in `hugo.toml`, una cartella `content/en/` con gli stessi nomi di file e un `i18n/en.toml`. I testi che oggi stanno nei file di `data/` andrebbero allora scritti in tutte e due le lingue.

## Pubblicazione

`.github/workflows/hugo.yml` costruisce il sito e lo pubblica su GitHub Pages a ogni push su `main`, come fa moca.camp.

Il dominio è `offgrid.olografix.org`. È scritto in `baseURL` dentro `hugo.toml` ed è impostato come dominio personalizzato nelle impostazioni Pages del repository; con la pubblicazione da GitHub Actions non serve un file `CNAME`. Nel DNS il nome `offgrid` è un record CNAME verso `metro-olografix.github.io`. Il sito usa percorsi assoluti per font, stile e immagini, quindi funziona solo servito dalla radice del dominio e non dall'indirizzo `github.io` con il nome del repository in coda.

## Anteprima social

`static/og.jpg` è l'immagine che compare quando qualcuno condivide un link al sito. Mostra solo il titolo e il disegno della rete, e viene da una pagina fatta apposta, `/og/` (`layouts/og.html`), che usa lo stesso disegno della home. La pagina è una bozza, quindi non finisce nel sito pubblicato.

Quando cambia il disegno o lo stato della rete si rigenera così, e poi si fa commit del file:

```sh
hugo server -D      # in un terminale: la -D serve a vedere la pagina /og/
scripts/og.sh       # in un altro
```

Servono Chromium e ImageMagick 7.
