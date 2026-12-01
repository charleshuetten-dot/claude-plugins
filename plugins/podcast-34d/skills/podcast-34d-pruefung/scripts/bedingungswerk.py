#!/usr/bin/env python3
"""Sucht im Proximus-5-Bedingungswerk und gibt die Fundstellen im Wortlaut aus.

Aufruf:  python3 bedingungswerk.py "<Suchbegriff>" [--kontext 2] [--treffer 8]
         python3 bedingungswerk.py "<Begriff>" --datei <pfad zur Textfassung>

Die Textfassung liegt im Projektwissen als
Proximus5_Privatkunden_Gesamt.pdf — trotz der Endung eine reine Textdatei.
Wird sie nicht gefunden, den Pfad mit --datei angeben.

Der Sinn: den Wortlaut der Bedingung sehen, ohne das ganze Werk in den Kontext
zu laden, und ohne aus dem Gedaechtnis zu behaupten, was dort steht.
"""

import argparse
import os
import re
import sys
import unicodedata

PFADE = [
    "/mnt/project/Proximus5_Privatkunden_Gesamt.pdf",
    "/mnt/user-data/uploads/Proximus5_Privatkunden_Gesamt.pdf",
    "Proximus5_Privatkunden_Gesamt.pdf",
]


def finde_datei(vorgabe=None):
    for p in ([vorgabe] if vorgabe else []) + PFADE:
        if p and os.path.exists(p):
            return p
    return None


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("begriff")
    ap.add_argument("--kontext", type=int, default=2,
                    help="Zeilen vor und nach dem Treffer")
    ap.add_argument("--treffer", type=int, default=8,
                    help="Höchstzahl ausgegebener Fundstellen")
    ap.add_argument("--datei", default=None)
    args = ap.parse_args()

    pfad = finde_datei(args.datei)
    if not pfad:
        print("Bedingungswerk nicht gefunden. Pfad mit --datei angeben.")
        return 2

    roh = open(pfad, encoding="utf-8", errors="replace").read()
    if roh[:2] == "PK":
        print(f"{pfad} ist eine Bilddatei ohne Textebene — nicht durchsuchbar.")
        return 2

    zeilen = unicodedata.normalize("NFC", roh).replace("\r\n", "\n").split("\n")
    muster = re.compile(re.escape(args.begriff), re.I)

    treffer = [i for i, z in enumerate(zeilen) if muster.search(z)]
    print(f"Quelle: {pfad}")
    print(f"Suchbegriff: {args.begriff}")
    print(f"Fundstellen: {len(treffer)}"
          + (f" — die ersten {args.treffer} werden gezeigt"
             if len(treffer) > args.treffer else ""))

    for i in treffer[:args.treffer]:
        a = max(0, i - args.kontext)
        b = min(len(zeilen), i + args.kontext + 1)
        print("\n" + "-" * 60)
        print(f"Zeile {i + 1}")
        for j in range(a, b):
            marke = ">" if j == i else " "
            print(f"{marke} {zeilen[j].strip()}")

    if not treffer:
        print("\nNichts gefunden. Anderen Begriff versuchen — das Werk benutzt oft "
              "die Bedingungssprache, nicht die Lehrbuchsprache.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
