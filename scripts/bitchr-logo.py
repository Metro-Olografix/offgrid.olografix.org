#!/usr/bin/env python3
"""Disegna un logo ANSI di BitchR come SVG, per la tavola di BitchR sul sito.

    python3 scripts/bitchr-logo.py /percorso/del/repo/bitchr 07 > assets/img/bitchr-logo.svg

Il primo argomento è la cartella del repository di BitchR, il secondo il logo: il numero, il nome o una parte del
nome, come per `bitchr --logos` (07, lutkax, pandur...). Il file .ans viene letto con il codice di BitchR stesso
(bitchr.ui.logo), che ha bisogno di prompt_toolkit.

Perché un SVG e non il testo: i caratteri a blocchi dell'arte ANSI (█ ▀ ▄ ░ ▒ ▓) si allineano solo con un font che
li ha tutti e con celle di misura esatta, e sul web questo cambia da un sistema all'altro. Qui ogni cella diventa
un rettangolo, quindi il disegno è identico ovunque e si ridimensiona con la pagina. I colori sono i sedici del
VGA, gli stessi che usa docs/logo_gallery.py nel repository di BitchR.
"""
import html
import sys

# La cella di un terminale 80x25: larga la metà di quanto è alta
CW, CH = 8, 16

VGA = {"ansiblack": "#000000", "ansired": "#aa0000", "ansigreen": "#00aa00", "ansiyellow": "#aa5500",
       "ansiblue": "#0000aa", "ansimagenta": "#aa00aa", "ansicyan": "#00aaaa", "ansigray": "#aaaaaa",
       "ansibrightblack": "#555555", "ansibrightred": "#ff5555", "ansibrightgreen": "#55ff55",
       "ansibrightyellow": "#ffff55", "ansibrightblue": "#5555ff", "ansibrightmagenta": "#ff55ff",
       "ansibrightcyan": "#55ffff", "ansiwhite": "#ffffff"}

# Che parte della cella riempie ogni carattere a blocchi: (x, y, larghezza, altezza) in frazioni, e opacità
BLOCCHI = {
    "█": (0, 0, 1, 1, 1.0),
    "▀": (0, 0, 1, .5, 1.0),
    "▄": (0, .5, 1, .5, 1.0),
    "▌": (0, 0, .5, 1, 1.0),
    "▐": (.5, 0, .5, 1, 1.0),
    "░": (0, 0, 1, 1, .25),
    "▒": (0, 0, 1, 1, .5),
    "▓": (0, 0, 1, 1, .75),
}

# La nota di copyright di BitchX, che la sua licenza chiede di riportare insieme all'opera
# (bitchr/logos/CREDITS.md nel repository di BitchR ha il testo completo della licenza)
NOTA = """  Logo di BitchX ridisegnato da kNt (shapeless) per BitchR, dicembre 2026.
  Origine: https://github.com/BitchX/BitchX1.3 - licenza BSD di BitchX, testo completo in bitchr/logos/CREDITS.md

  Copyright (c) 1990 Michael Sandroff.
  Copyright (c) 1991, 1992 Troy Rollo.
  Copyright (c) 1992-1996 Matthew Green.
  Copyright 1993, 1997 Jeremy Nelson.
  Copyright 1994 Jake Khuon.
  Copyright 1995, 1998 Jeremy Nelson and others ("EPIC Software Labs").
  Copyright 1996-2004 Colten Edwards et al.
  Copyright 2008-2012 Kevin Easton et al.
  All rights reserved."""


def colori(stile):
    """Da uno stile di prompt_toolkit ('ansigray bg:ansiblue bold') ai colori di testo e di fondo."""
    testo, fondo = VGA["ansigray"], VGA["ansiblack"]
    for parola in stile.split():
        if parola.startswith("bg:"):
            fondo = VGA.get(parola[3:], fondo)
        elif parola.startswith("fg:"):
            testo = VGA.get(parola[3:], testo)
        elif parola in VGA:
            testo = VGA[parola]
    return testo, fondo


def numero(n):
    return ("%g" % n)


def main(repo, nome):
    sys.path.insert(0, repo)
    from bitchr.ui.logo import ansi_file, bx_name, find_bx, size

    percorso = find_bx(nome)
    righe = ansi_file(percorso)
    colonne, quante = size(righe)

    rettangoli = {}   # (colore, opacità) -> pezzi di tracciato, uno per rettangolo
    fondi = {}        # colore di fondo -> pezzi di tracciato
    scritte = []      # (x, y, colore, testo) per le lettere vere, come le firme

    def aggiungi(dove, chiave, x, y, w, h):
        dove.setdefault(chiave, []).append("M%s %sh%sv%sh-%sz" % (numero(x), numero(y), numero(w), numero(h), numero(w)))

    for r, riga in enumerate(righe):
        c = 0
        for stile, testo_riga in riga:
            testo, fondo = colori(stile)
            inizio = c
            # il fondo di tutta la corsa, se non è il nero della tavola
            if fondo != VGA["ansiblack"]:
                aggiungi(fondi, fondo, c * CW, r * CH, len(testo_riga) * CW, CH)
            parola, parola_x = "", 0
            for ch in testo_riga:
                if ch in BLOCCHI:
                    fx, fy, fw, fh, op = BLOCCHI[ch]
                    aggiungi(rettangoli, (testo, op), (c + fx) * CW, (r + fy) * CH, fw * CW, fh * CH)
                if ch not in BLOCCHI and ch != " ":
                    if not parola:
                        parola_x = c
                    parola += ch
                elif parola:
                    scritte.append((parola_x, r, testo, parola))
                    parola = ""
                c += 1
            if parola:
                scritte.append((parola_x, r, testo, parola))
            del inizio

    W, H = colonne * CW, quante * CH
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" shape-rendering="crispEdges">' % (W, H, W, H)]
    out.append("<!--\n  %s: bx:%s, %d colonne per %d righe. Generato da scripts/bitchr-logo.py, non modificare a mano.\n\n%s\n-->"
               % (percorso.name, bx_name(percorso), colonne, quante, NOTA))
    out.append('<rect width="%d" height="%d" fill="#000"/>' % (W, H))
    for colore, pezzi in fondi.items():
        out.append('<path fill="%s" d="%s"/>' % (colore, "".join(pezzi)))
    for (colore, op), pezzi in rettangoli.items():
        opacita = "" if op == 1 else ' fill-opacity="%s"' % numero(op)
        out.append('<path fill="%s"%s d="%s"/>' % (colore, opacita, "".join(pezzi)))
    if scritte:
        # Le lettere: ogni parola è stirata sulla larghezza esatta delle sue celle, qualunque font monospace ci sia
        out.append('<g font-family="\'DejaVu Sans Mono\',Menlo,Consolas,\'Liberation Mono\',monospace" font-size="13" font-weight="bold" shape-rendering="auto">')
        for x, r, colore, parola in scritte:
            out.append('<text x="%d" y="%d" fill="%s" textLength="%d" lengthAdjust="spacingAndGlyphs">%s</text>'
                       % (x * CW, r * CH + 12, colore, len(parola) * CW, html.escape(parola)))
        out.append("</g>")
    out.append("</svg>")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
