#!/usr/bin/env python3
"""Mechanische Kontrolle einer Podcast-Prueffassung fuer 'Sachkunde im Ohr'.

Aufruf:  python3 pruefe_skript.py <pfad-zur-prueffassung.md>

Prueft nur, was ohne Fachurteil pruefbar ist. Die fachliche Richtigkeit
bleibt Sache von Charles.
"""

import re
import sys
import unicodedata

WOERTER_PRO_MINUTE = 140
ZIEL_MIN, ZIEL_MAX = 13.0, 16.0
GRENZE_MIN, GRENZE_MAX = 10.0, 20.0
MAX_TAGS = 8
MAX_GAST_WOERTER = 200
MAX_UNTERBRECHUNGEN = 2
MAX_SATZWOERTER = 25

# Outro: letzter HOST-Block jeder Folge, eigener dritter Teil. Fester Anfang,
# danach der wechselnde Schlusssatz. Eingefuehrt am 2. Dezember 2026.
OUTRO_ANFANG = "Das war Sachkunde im Ohr. Was bei mir hängen bleibt:"
MAX_OUTRO_WOERTER = 30

# Kundenstimme in Fallfolgen (Entscheidung 16. Dezember 2026): dritte Kennung
# KUNDE, nur wenn die Besetzungszeile eine Kundenstimme nennt. Jeder KUNDE-Block
# beginnt mit dem Akzent-Tag der Stimme; dieser Tag zaehlt nicht gegen das
# Budget. Dialektwoerter im Kundentext sind gewollt.
MAX_KUNDE_WOERTER = 60
KUNDENSTIMMEN = {
    "madeleine": "saxon",
    "bettina": "bavarian",
    "maresi": "viennese",
    "markus": "berlin",
    "zerk": "franconian",
}
AKZENT_RE = re.compile(r"^\[\s*strong\s+(\w+)\s+accent\s*\]", re.I)
SPRECHER = "HOST|GAST|KUNDE"

# Abkuerzungen, die gesprochen falsch betont werden.
ABKUERZUNGEN = [
    (r"§", "Paragrafenzeichen"),
    (r"%", "Prozentzeichen"),
    (r"€", "Eurozeichen"),
    (r"\bVVG\b", "VVG"),
    (r"\bBGB\b", "BGB"),
    (r"\bGewO\b", "GewO"),
    (r"\bAVB\b", "AVB"),
    (r"\bVersVermV\b", "VersVermV"),
    (r"\bVAG\b", "VAG"),
    (r"\bIHK\b", "IHK"),
    (r"\bz\.\s?B\.", "z. B."),
    (r"\bbzw\.", "bzw."),
    (r"\bd\.\s?h\.", "d. h."),
    (r"\bu\.\s?a\.", "u. a."),
    (r"\bca\.", "ca."),
    (r"\bAbs\.", "Abs."),
    (r"\bNr\.", "Nr."),
    (r"\bArt\.", "Art."),
    (r"\bevtl\.", "evtl."),
    (r"\bggf\.", "ggf."),
    (r"\binkl\.", "inkl."),
    (r"\bmax\.", "max."),
    (r"\bmind\.", "mind."),
]

# Bestaetigungsfloskeln, die den KI-Klang erzeugen.
FLOSKELN = [
    "absolut", "wow", "spannend", "guter punkt", "sehr guter punkt",
    "genau!", "richtig!", "total", "krass", "unglaublich",
    "das ist ein wirklich", "sehr interessant", "interessant!",
    "voll", "mega", "auf jeden fall!", "definitiv!", "genau so ist es",
    "das stimmt", "da hast du recht", "guter einwand", "gute frage",
]

# Nebensatzeinleitungen fuer die Schachtelsatzpruefung.
SUBJUNKTIONEN = [
    "weil", "dass", "obwohl", "damit", "waehrend", "während", "nachdem",
    "bevor", "sobald", "falls", "indem", "sodass", "wenn", "wobei",
    "sofern", "zumal", "obgleich", "soweit", "seitdem",
]
RELATIV = [", der ", ", die ", ", das ", ", dem ", ", den ", ", welche",
           ", deren ", ", dessen "]

# Begriffe, die im falschen Rechtsgebiet stehen.
FALSCHE_BEGRIFFE = {
    "schuldfähigkeit": "strafrechtlicher Begriff — zivilrechtlich heisst es "
                       "Deliktsfaehigkeit beziehungsweise Verantwortlichkeit",
    "schuldunfähigkeit": "pruefen: im Zivilrecht Paragraf 827 des Buergerlichen "
                         "Gesetzbuchs, nicht der strafrechtliche Begriff",
}

TAG_RE = re.compile(r"\[([^\]\n]{1,60})\]")
IPA_RE = re.compile(r"/[^/\n]{2,40}/")


def lade(pfad):
    with open(pfad, encoding="utf-8") as f:
        return f.read()


def normalisiere(text):
    return unicodedata.normalize("NFC", text)


def hole_skript(text):
    """Schneidet den Sprechtext zwischen '## Skript' und dem naechsten '##' heraus."""
    m = re.search(r"^##\s*Skript\s*$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    ende = re.search(r"^##\s+", rest, re.M)
    koerper = rest[:ende.start()] if ende else rest
    versatz = text[:m.end()].count("\n")
    return koerper, versatz


def ohne_kennung(text):
    return re.sub(r"^\s*(" + SPRECHER + r")\s*:\s*", "", text, flags=re.M)


def bloecke(skript):
    """Liefert (sprecher, text, zeilennummer) je Sprecherblock."""
    ergebnis = []
    aktuell = None
    puffer = []
    start = 0
    for i, zeile in enumerate(skript.split("\n"), 1):
        m = re.match(r"^\s*(" + SPRECHER + r")\s*:\s*(.*)$", zeile)
        if m:
            if aktuell:
                ergebnis.append((aktuell, "\n".join(puffer).strip(), start))
            aktuell, puffer, start = m.group(1), [m.group(2)], i
        elif aktuell is not None:
            puffer.append(zeile)
    if aktuell:
        ergebnis.append((aktuell, "\n".join(puffer).strip(), start))
    return ergebnis


def sprechtext(text):
    """Text ohne Tags und ohne Lautschrift — das, was zaehlt."""
    return IPA_RE.sub(" ", TAG_RE.sub(" ", text))


def woerter(text):
    return re.findall(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß\-']*", text)


def saetze(text):
    roh = re.split(r"(?<=[.!?…])\s+", text.replace("\n", " "))
    return [s.strip() for s in roh if len(woerter(s)) > 2]


def pruefe(pfad):
    text = normalisiere(lade(pfad))
    fehler, hinweise, kennzahlen = [], [], []

    # --- Kopf ---
    for feld, label in [(r"\*\*Rahmenstoffplan:\*\*", "Rahmenstoffplan"),
                        (r"\*\*Besetzung:\*\*", "Besetzung"),
                        (r"\*\*Rechtsstand:\*\*", "Rechtsstand")]:
        if not re.search(feld, text):
            fehler.append(f"Kopfzeile fehlt: {label}")
    if not re.search(r"^##\s*Pr(ü|ue)fhinweise\s*$", text, re.M):
        fehler.append("Abschnitt 'Prüfhinweise' fehlt")

    kundin = None
    besetzung = re.search(r"^\*\*Besetzung:\*\*(.*)$", text, re.M)
    if besetzung:
        km = re.search(r"KUNDE\s+(\w+)", besetzung.group(1))
        if km:
            kundin = km.group(1).lower()
            if kundin not in KUNDENSTIMMEN:
                fehler.append(f"Besetzung nennt KUNDE {km.group(1)} — keine Stimme aus "
                              f"dem Kundenpool ({', '.join(k.title() for k in KUNDENSTIMMEN)})")

    geschnitten = hole_skript(text)
    if geschnitten is None:
        fehler.append("Abschnitt '## Skript' nicht gefunden — Prüfung abgebrochen")
        return fehler, hinweise, kennzahlen
    skript, versatz = geschnitten

    bl = bloecke(skript)
    bl = [(a, b, c + versatz) for a, b, c in bl]
    if not bl:
        fehler.append("Keine HOST-/GAST-/KUNDE-Blöcke gefunden — Prüfung abgebrochen")
        return fehler, hinweise, kennzahlen

    rein = ohne_kennung(sprechtext(skript))
    anzahl = len(woerter(rein))
    minuten = anzahl / WOERTER_PRO_MINUTE
    kennzahlen.append(f"Wörter (ohne Kennungen und Tags): {anzahl}")
    kennzahlen.append(f"Geschätzte Laufzeit: {minuten:.1f} Minuten")
    kennzahlen.append(f"Blöcke: {len(bl)} "
                      f"({sum(1 for s, _, _ in bl if s == 'HOST')} HOST / "
                      f"{sum(1 for s, _, _ in bl if s == 'GAST')} GAST" +
                      (f" / {sum(1 for s, _, _ in bl if s == 'KUNDE')} KUNDE"
                       if any(s == 'KUNDE' for s, _, _ in bl) else "") + ")")

    if minuten < GRENZE_MIN or minuten > GRENZE_MAX:
        fehler.append(f"Laufzeit {minuten:.1f} min liegt ausserhalb von "
                      f"{GRENZE_MIN:.0f} bis {GRENZE_MAX:.0f} Minuten")
    elif not (ZIEL_MIN <= minuten <= ZIEL_MAX):
        hinweise.append(f"Laufzeit {minuten:.1f} min liegt ausserhalb des "
                        f"Zielkorridors {ZIEL_MIN:.0f} bis {ZIEL_MAX:.0f} Minuten")

    # --- Audio-Tags ---
    akzent_tags = 0
    for sprecher, inhalt, _ in bl:
        if sprecher == "KUNDE" and AKZENT_RE.match(inhalt.strip()):
            akzent_tags += 1
    tags = TAG_RE.findall(skript)
    alle_tags = len(tags)
    tags = [t for t in tags if not AKZENT_RE.match("[" + t + "]")] \
        + [t for t in tags if AKZENT_RE.match("[" + t + "]")][akzent_tags:]
    kennzahlen.append(f"Audio-Tags: {len(tags)} " +
                      (f"({', '.join(tags)})" if tags else "") +
                      (f" — dazu {akzent_tags} Akzent-Tag(s) der Kundenstimme, ausserhalb "
                       "des Budgets" if akzent_tags else ""))
    if len(tags) > MAX_TAGS:
        fehler.append(f"{len(tags)} Audio-Tags — erlaubt sind höchstens {MAX_TAGS}")

    ipa = IPA_RE.findall(skript)
    if ipa:
        hinweise.append(f"Lautschrift verwendet ({len(ipa)}x: {', '.join(ipa)}) — "
                        "gehört in die Prüfhinweise und muss abgehört werden")

    # --- Ziffern ---
    for nr, zeile in enumerate(skript.split("\n"), 1 + versatz):
        for treffer in re.finditer(r"\d+", sprechtext(zeile)):
            fehler.append(f"Zeile {nr}: Ziffer '{treffer.group()}' im Sprechtext — "
                          "ausschreiben")

    # --- Abkuerzungen ---
    for muster, label in ABKUERZUNGEN:
        for nr, zeile in enumerate(skript.split("\n"), 1 + versatz):
            if re.search(muster, sprechtext(zeile)):
                fehler.append(f"Zeile {nr}: '{label}' im Sprechtext — ausschreiben")

    # --- Falsche Rechtsbegriffe ---
    klein = rein.lower()
    for begriff, grund in FALSCHE_BEGRIFFE.items():
        if begriff in klein:
            fehler.append(f"'{begriff}': {grund}")

    # --- Verortung ---
    paragrafen = re.findall(r"Paragraf(?:en)?\s+([A-Za-zäöüß\- ]{3,40})", rein)
    kennzahlen.append(f"Paragrafennennungen: {len(paragrafen)}")
    gesetze = re.findall(r"\b\w*(?:[Gg]esetz(?:buch|buchs|es)?|[Oo]rdnung|[Vv]erordnung)\b", rein)
    kennzahlen.append(f"Gesetzesnennungen: {len(gesetze)}")
    if not gesetze and "rechtsprechung" not in rein.lower():
        hinweise.append("Weder ein Gesetz noch die Rechtsprechung genannt — prüfen, "
                        "ob jedes Rechtsinstitut verortet ist")
    if len(paragrafen) > 3:
        hinweise.append(f"{len(paragrafen)} Paragrafennummern im Sprechtext — "
                        "Nummern nur, wo die Prüfung sie abfragt; sonst in die Prüfhinweise")
    for wendung in ["steht im Gesetz", "regelt das Gesetz", "sagt das Gesetz",
                    "im Gesetz geregelt", "das Gesetz sieht vor"]:
        if wendung.lower() in klein:
            fehler.append(f"Pauschale Verortung: '{wendung}' — konkreten Paragrafen "
                          "nennen oder ausdrücklich auf die Rechtsprechung verweisen")
    if "kausalität" in klein and "rechtsprechung" not in klein:
        hinweise.append("Kausalität genannt, aber 'Rechtsprechung' kommt nicht vor — "
                        "adäquate Kausalität steht in keinem Paragrafen")

    # --- Outro ---
    outro_index = None
    kopf = text[:text.find(skript)] if skript in text else text
    hat_outro_zeile = re.search(r"^\*\*Outro:\*\*", kopf, re.M) is not None
    hat_schnitt_zeile = re.search(r"^\*\*Schnitt:\*\*", kopf, re.M) is not None
    kandidaten = [i for i, (s, inh, _) in enumerate(bl)
                  if sprechtext(inh).strip().startswith("Das war Sachkunde im Ohr")]
    if hat_outro_zeile:
        if not kandidaten:
            fehler.append("Kopfzeile Outro vorhanden, aber kein Block beginnt mit "
                          "'Das war Sachkunde im Ohr' — das Vertonungsskript bricht ab")
        else:
            outro_index = kandidaten[-1]
            o_sprecher, o_inhalt, o_zeile = bl[outro_index]
            o_text = sprechtext(o_inhalt).strip()
            if outro_index != len(bl) - 1:
                fehler.append(f"Zeile {o_zeile}: Das Outro muss der letzte Block sein")
            if o_sprecher != "HOST":
                fehler.append(f"Zeile {o_zeile}: Das Outro spricht Nora — Kennung HOST")
            if not o_text.startswith(OUTRO_ANFANG):
                fehler.append(f"Zeile {o_zeile}: Das Outro beginnt nicht mit dem festen "
                              f"Anfang '{OUTRO_ANFANG}'")
            rest = o_text[len(OUTRO_ANFANG):] if o_text.startswith(OUTRO_ANFANG) else ""
            if o_text.startswith(OUTRO_ANFANG) and len(woerter(rest)) < 3:
                fehler.append(f"Zeile {o_zeile}: Nach dem festen Anfang fehlt der Schlusssatz")
            if TAG_RE.search(o_inhalt):
                hinweise.append(f"Zeile {o_zeile}: Audio-Tag im Outro — Nora lacht nicht "
                                "über die eigene Pointe")
            n_outro = len(woerter(o_text))
            kennzahlen.append(f"Outro: {n_outro} Wörter")
            if n_outro > MAX_OUTRO_WOERTER:
                hinweise.append(f"Zeile {o_zeile}: Outro mit {n_outro} Wörtern — "
                                f"über {MAX_OUTRO_WOERTER} wird es länger als rund zwölf Sekunden")
            hinweise.append(f"Zeile {o_zeile}: Der Schlusssatz ist belegpflichtig wie jeder "
                            "andere — in die Belegtabelle aufnehmen")
    elif kandidaten:
        fehler.append(f"Zeile {bl[kandidaten[-1]][2]}: Outro-Block gefunden, aber die "
                      "Kopfzeile **Outro:** fehlt — das Vertonungsskript trennt ihn nicht ab")
    elif hat_schnitt_zeile:
        hinweise.append("Kein Outro — seit dem 2. Dezember 2026 endet jede Folge mit "
                        "Noras Schlusssatz (Kopfzeile **Outro:** und letzter HOST-Block)")

    # --- Kundenstimme ---
    kunde_bloecke = [(inh, z) for sp, inh, z in bl if sp == "KUNDE"]
    if kunde_bloecke and kundin is None:
        fehler.append(f"Zeile {kunde_bloecke[0][1]}: KUNDE-Block, aber die Besetzungszeile "
                      "nennt keine Kundenstimme (Muster: · KUNDE Bettina als Frau Haas) — das "
                      "Vertonungsskript findet keine Stimme")
    if kundin and not kunde_bloecke:
        hinweise.append("Besetzung nennt eine Kundenstimme, aber kein KUNDE-Block spricht")
    if kunde_bloecke and kundin in KUNDENSTIMMEN:
        soll = KUNDENSTIMMEN[kundin]
        for inh, z in kunde_bloecke:
            am = AKZENT_RE.match(inh.strip())
            if not am:
                fehler.append(f"Zeile {z}: KUNDE-Block beginnt nicht mit dem Akzent-Tag "
                              f"[strong {soll.title()} accent] — ohne ihn kommt der "
                              "Dialekt nicht durch")
            elif am.group(1).lower() != soll:
                fehler.append(f"Zeile {z}: Akzent-Tag '{am.group(0)}' passt nicht zur "
                              f"Stimme {kundin.title()} (fest: {soll.title()})")
        hinweise.append(f"{len(kunde_bloecke)} KUNDE-Blöcke — von Hand prüfen: Fachbegriffe, "
                        "Beträge und Prüfungsstoff hochdeutsch geschrieben, Dialekt nur in "
                        "Füllwörtern und Endungen, keine Karikatur")

    # --- Bloecke ---
    for index, (sprecher, inhalt, zeile) in enumerate(bl):
        rein_block = sprechtext(inhalt).strip().rstrip('"\u201c\u201d\'')
        laenge = len(woerter(rein_block))
        if sprecher == "HOST":
            if index == outro_index:
                pass  # das Outro endet auf der Pointe, nicht auf einer Frage
            elif not rein_block.endswith("?") and not rein_block.endswith("-"):
                fehler.append(f"Zeile {zeile}: HOST-Block endet nicht mit einer Frage")
        elif sprecher == "KUNDE":
            if laenge > MAX_KUNDE_WOERTER:
                hinweise.append(f"Zeile {zeile}: KUNDE-Block mit {laenge} Wörtern — "
                                f"über {MAX_KUNDE_WOERTER} erklärt der Kunde statt zu fragen")
        else:
            if laenge > MAX_GAST_WOERTER:
                hinweise.append(f"Zeile {zeile}: GAST-Block mit {laenge} Wörtern — "
                                f"über {MAX_GAST_WOERTER} kippt es ins Vorlesen")
        if laenge == 0:
            fehler.append(f"Zeile {zeile}: leerer {sprecher}-Block")

    abbrueche = [z for _, inh, z in bl if sprechtext(inh).strip().endswith("-")]
    kennzahlen.append(f"Unterbrechungen: {len(abbrueche)}")
    if len(abbrueche) > MAX_UNTERBRECHUNGEN:
        fehler.append(f"{len(abbrueche)} Unterbrechungen — erlaubt sind höchstens "
                      f"{MAX_UNTERBRECHUNGEN}")

    doppelt = [b[2] for i, b in enumerate(bl[1:], 1) if b[0] == bl[i - 1][0]]
    for zeile in doppelt:
        hinweise.append(f"Zeile {zeile}: zwei Blöcke desselben Sprechers "
                        "hintereinander — Wechsel prüfen")

    # --- Floskeln ---
    for floskel in FLOSKELN:
        for nr, zeile in enumerate(skript.split("\n"), 1 + versatz):
            if floskel in sprechtext(zeile).lower():
                fehler.append(f"Zeile {nr}: Füllfloskel '{floskel}'")

    # --- Saetze ---
    lang, schachtel = [], []
    for satz in saetze(rein):
        w = woerter(satz)
        if len(w) > MAX_SATZWOERTER:
            lang.append(f"{len(w)} Wörter: {satz[:70]}…")
        klein_satz = satz.lower()
        n = sum(1 for s in SUBJUNKTIONEN
                if re.search(r"\b" + s + r"\b", klein_satz))
        n += sum(1 for r in RELATIV if r in klein_satz)
        if n > 1:
            schachtel.append(f"{n} Nebensätze: {satz[:70]}…")
    for eintrag in lang:
        hinweise.append(f"Langer Satz — {eintrag}")
    for eintrag in schachtel:
        hinweise.append(f"Schachtelsatz — {eintrag}")

    # --- Siezen (der Kunde siezt den Vermittler — das ist gewollt) ---
    kunde_zeilen = set()
    for sp, inh, z in bl:
        if sp == "KUNDE":
            kunde_zeilen.update(range(z, z + inh.count("\n") + 1))
    for nr, zeile in enumerate(skript.split("\n"), 1 + versatz):
        if nr in kunde_zeilen:
            continue
        s = sprechtext(zeile)
        if re.search(r"\bIhnen\b|\bIhre[rsmn]?\b|(?<![.!?…]\s)(?<!^)\bSie\b", s):
            hinweise.append(f"Zeile {nr}: mögliche Sie-Anrede — im Podcast wird geduzt")

    # --- Verbotene Steuerzeichen ---
    if re.search(r"<break", skript):
        fehler.append("Pausenbefehl in spitzen Klammern — Eleven v4 unterstützt "
                      "kein SSML, wird mitgelesen")
    if re.search(r"<phoneme", skript):
        fehler.append("Phonem-Tag in spitzen Klammern — Eleven v4 unterstützt "
                      "kein SSML; Lautschrift zwischen Schrägstrichen verwenden")

    return fehler, hinweise, kennzahlen


def main():
    if len(sys.argv) != 2:
        print("Aufruf: python3 pruefe_skript.py <prueffassung.md>")
        return 2
    fehler, hinweise, kennzahlen = pruefe(sys.argv[1])

    print("KENNZAHLEN")
    for k in kennzahlen:
        print(f"  {k}")
    print()
    print(f"FEHLER ({len(fehler)}) — vor der Übergabe an Charles beheben")
    for f in fehler:
        print(f"  - {f}")
    if not fehler:
        print("  keine")
    print()
    print(f"HINWEISE ({len(hinweise)}) — abwägen, nicht blind ändern")
    for h in hinweise:
        print(f"  - {h}")
    if not hinweise:
        print("  keine")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
