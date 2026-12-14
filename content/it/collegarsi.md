---
title: "Collegarsi"
description: "Per chi ha già una radio LoRa: i parametri della rete di Abruzzo Off-Grid e i passi per entrarci. Il collegamento via Internet arriverà su questa pagina."
lead: "Questa guida è per chi ha già una radio LoRa e sa usare un terminale. La rete è aperta via radio a Pescara e a L'Aquila, e qui ci sono i parametri e i passi per entrarci. Chi parte da zero fa prima a passare in sede, dove la impostiamo insieme."
layout: guida
---

## Che cosa serve

Servono una scheda LoRa per la banda 868 MHz con radio SX1262 e la sua antenna, per esempio una Heltec V3 o una RAK4631, e un computer su cui far girare Reticulum. Se devi ancora comprare la scheda, la pagina [Hardware](https://kb.olografix.org/it/lora/hardware) della knowledge base confronta i modelli.

Collega sempre l'antenna prima di dare corrente: una radio che trasmette senza antenna può rovinarsi.

## I parametri LoRa

{{< parametri-lora >}}

Tutti i nodi della rete usano questi valori. Con uno solo diverso la tua radio non sente le altre.

## Passo per passo

1. Installa Reticulum, che porta con sé i comandi `rnsd`, `rnstatus` e `rnodeconf`.

   ```
   pip install rns
   ```

2. Metti sulla scheda il firmware RNode, quello che la trasforma in un'interfaccia radio per Reticulum. Il comando chiede il modello e fa il resto.

   ```
   rnodeconf --autoinstall
   ```

3. Avvia `rnsd` una prima volta, così crea il file `~/.reticulum/config`, poi fermalo con Ctrl-C. Apri il file e aggiungi questa interfaccia sotto `[interfaces]`, cambiando `port` con la porta seriale della tua scheda.

   {{< config-lora >}}

4. Avvia di nuovo `rnsd` e, in un altro terminale, controlla con `rnstatus` che l'interfaccia sia attiva. Dopo qualche minuto `rnpath -t` elenca i nodi di cui la tua radio ha sentito l'announce, cioè il messaggio con cui ogni nodo dice alla rete di esistere.

5. Apri un client. Vanno bene Sideband, MeshChat e NomadNet, e ci sono i nostri: [BitchR](/#bitchr) nel terminale, [Bothy](/#bothy) su un T-Deck Max, [Cairn](/#cairn) sulla scrivania.

## Le regole della radio

Intorno a 868 MHz la norma europea ETSI EN 300 220 consente al massimo 25 mW ERP, cioè circa 14 dBm con un'antenna senza guadagno, e un duty cycle dell'1%: ogni radio può trasmettere per 36 secondi in un'ora. Non serve nessuna licenza, ma i limiti valgono per chiunque. Se monti un'antenna con guadagno, abbassa `txpower` della stessa quantità.

BitchR tiene il conto per te e mostra nella barra di stato l'airtime consumato nell'ultima ora.

## Via TCP

{{< tcp >}}

## Le stanze

{{< stanze >}}

## Se qualcosa non va

Porta la scheda in sede: a Pescara ci troviamo il lunedì sera, a L'Aquila il martedì. Oppure scrivi alla sede più vicina, gli indirizzi sono in [Partecipa](/#partecipa). Per un problema con uno dei nostri strumenti, apri una issue nel suo repository su GitHub.

Se cerchi invece la mesh Meshtastic, la guida è nella [knowledge base](https://kb.olografix.org/it/lora/meshtastic).
