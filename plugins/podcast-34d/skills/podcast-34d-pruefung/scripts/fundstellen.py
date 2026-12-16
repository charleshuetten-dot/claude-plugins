#!/usr/bin/env python3
"""Zieht Fundstellen und belegpflichtige Aussagen aus einer Podcast-Prueffassung.

Aufruf:  python3 fundstellen.py <prueffassung.md>

Das Skript entscheidet nichts fachlich. Es macht sichtbar, was belegt werden
muss, rechnet die ausgeschriebenen Paragrafennummern zurueck in Ziffern und
nennt zu jeder Fundstelle die Adresse, unter der sie nachzulesen ist.
Gelesen werden der Sprechtext und die Pruefhinweise; dort duerfen Ziffern,
Paragrafenzeichen und Gesetzeskuerzel stehen.
"""

import re
import sys
import unicodedata

EINER = {
    "null": 0, "ein": 1, "eine": 1, "eins": 1, "zwei": 2, "drei": 3, "vier": 4,
    "fünf": 5, "sechs": 6, "sieben": 7, "acht": 8, "neun": 9,
}
ZEHNER = {
    "zehn": 10, "elf": 11, "zwölf": 12, "dreizehn": 13, "vierzehn": 14,
    "fünfzehn": 15, "sechzehn": 16, "siebzehn": 17, "achtzehn": 18,
    "neunzehn": 19, "zwanzig": 20, "dreißig": 30, "dreissig": 30,
    "vierzig": 40, "fünfzig": 50, "sechzig": 60, "siebzig": 70,
    "achtzig": 80, "neunzig": 90,
}

GESETZE = {
    "bürgerlichen gesetzbuch": ("bgb", "Bürgerliches Gesetzbuch"),
    "bürgerlichen gesetzbuchs": ("bgb", "Bürgerliches Gesetzbuch"),
    "bürgerliches gesetzbuch": ("bgb", "Bürgerliches Gesetzbuch"),
    "versicherungsvertragsgesetz": ("vvg_2008", "Versicherungsvertragsgesetz"),
    "versicherungsvertragsgesetzes": ("vvg_2008", "Versicherungsvertragsgesetz"),
    "gewerbeordnung": ("gewo", "Gewerbeordnung"),
    "versicherungsvermittlungsverordnung": ("versvermv_2018",
                                            "Versicherungsvermittlungsverordnung"),
    "handelsgesetzbuch": ("hgb", "Handelsgesetzbuch"),
    "handelsgesetzbuchs": ("hgb", "Handelsgesetzbuch"),
    "straßenverkehrsgesetz": ("stvg", "Straßenverkehrsgesetz"),
    "straßenverkehrsgesetzes": ("stvg", "Straßenverkehrsgesetz"),
    "pflichtversicherungsgesetz": ("pflvg", "Pflichtversicherungsgesetz"),
    "pflichtversicherungsgesetzes": ("pflvg", "Pflichtversicherungsgesetz"),
    "versicherungsaufsichtsgesetz": ("vag_2016", "Versicherungsaufsichtsgesetz"),
    "versicherungsaufsichtsgesetzes": ("vag_2016", "Versicherungsaufsichtsgesetz"),
    "vvg-informationspflichtenverordnung": ("vvg-infov",
                                            "VVG-Informationspflichtenverordnung"),
}

# Abkuerzungen, wie sie in den Pruefhinweisen stehen (im Sprechtext verboten).
KUERZEL = {
    "bgb": "bürgerliches gesetzbuch", "vvg": "versicherungsvertragsgesetz",
    "vag": "versicherungsaufsichtsgesetz", "gewo": "gewerbeordnung",
    "hgb": "handelsgesetzbuch", "stvg": "straßenverkehrsgesetz",
    "pflvg": "pflichtversicherungsgesetz",
    "versvermv": "versicherungsvermittlungsverordnung",
    "vvg-infov": "vvg-informationspflichtenverordnung",
}

# Gesetzesnennung als Muster: ausgeschriebener Name oder Kuerzel.
_NAMEN = sorted(set(list(GESETZE) + list(KUERZEL)), key=len, reverse=True)
GESETZ_RE = re.compile(
    r"(?<![\w-])(" + "|".join(re.escape(n) for n in _NAMEN) + r")(?![\w-])", re.I)

# Woerter, die eine belegpflichtige Aussage ankuendigen.
BELEGWOERTER = [
    "prozent", "euro", "frist", "tage", "tagen", "wochen", "woche", "monate",
    "monaten", "monat", "jahre", "jahren", "jahr", "lebensjahr", "höchstens",
    "mindestens", "spätestens", "innerhalb", "beträgt", "grenze", "summe",
    "stunden", "verjährt", "verjährung", "paragraf", "paragrafen",
]

TAG_RE = re.compile(r"\[[^\]\n]{1,60}\]")


def zahl(wort):
    """Wandelt ein ausgeschriebenes deutsches Zahlwort in eine Ziffer."""
    w = wort.lower().replace("ß", "ß").strip()
    if not w:
        return None
    if "tausend" in w:
        links, rechts = w.split("tausend", 1)
        a = zahl(links) if links else 1
        b = zahl(rechts) if rechts else 0
        return None if a is None or b is None else a * 1000 + b
    if "hundert" in w:
        links, rechts = w.split("hundert", 1)
        a = zahl(links) if links else 1
        b = zahl(rechts) if rechts else 0
        return None if a is None or b is None else a * 100 + b
    if "und" in w:
        links, rechts = w.split("und", 1)
        a, b = EINER.get(links), ZEHNER.get(rechts)
        return None if a is None or b is None else a + b
    if w in ZEHNER:
        return ZEHNER[w]
    if w in EINER:
        return EINER[w]
    return None


def zahlwort_vorhanden(satz):
    k = satz.lower()
    if any(re.search(r"\b" + w + r"\b", k) for w in list(EINER) + list(ZEHNER)):
        return True
    return "hundert" in k or "tausend" in k


def hole_abschnitt(text, titel):
    """Schneidet den Abschnitt '## <titel>' bis zum naechsten '## ' heraus."""
    m = re.search(r"^##\s*" + titel + r"\s*$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    ende = re.search(r"^##\s+", rest, re.M)
    return rest[:ende.start()] if ende else rest


def hole_skript(text):
    abschnitt = hole_abschnitt(text, "Skript")
    return text if abschnitt is None else abschnitt


def saetze(text):
    text = TAG_RE.sub(" ", text)
    text = re.sub(r"^\s*(HOST|GAST|KUNDE)\s*:\s*", "", text, flags=re.M)
    roh = re.split(r"(?<=[.!?…])\s+", text.replace("\n", " "))
    return [re.sub(r"\s+", " ", s).strip() for s in roh if len(s.split()) > 2]


def gesetz_zu(name):
    """Liefert (slug, Anzeigename) zu einer Gesetzesnennung."""
    k = name.lower()
    k = KUERZEL.get(k, k)
    return GESETZE.get(k, (None, name))


ZAHL = r"(\d+|[a-zäöüß]+)"
PARAGRAF_RE = re.compile(
    r"(?:Paragraf(?:en)?\s+|§§?\s*)" + ZAHL + r"(\s*[a-z]\b)?"
    r"((?:,?\s*(?:Absatz|Abs\.|Satz|S\.|Nummer|Nr\.)\s*" + ZAHL + r")*)",
    re.I)


def fundstellen(text):
    """Findet Paragrafen als Zahlwort oder Ziffer, mit oder ohne Absatz.

    Das Gesetz wird zuerst hinter dem Paragrafen gesucht ('Paragraf eins des
    Versicherungsvertragsgesetzes', 'Paragraf 19 Absatz 1 VVG'). Steht dort
    keins, gilt die letzte Gesetzesnennung davor im selben Satz beziehungsweise
    in derselben Tabellenzeile ('im Versicherungsvertragsgesetz ... in
    Paragraf eins').
    """
    treffer = []
    for zeile in text.split("\n"):
        for m in PARAGRAF_RE.finditer(zeile):
            roh = m.group(1)
            nr = int(roh) if roh.isdigit() else zahl(roh)
            if nr is None and not roh.isdigit() and roh.lower() in ("des", "der"):
                continue
            buchstabe = (m.group(2) or "").strip().lower()
            zusatz = re.sub(r"\s+", " ", (m.group(3) or "")).strip(" ,")
            danach = zeile[m.end():m.end() + 60]
            g = re.match(r"\s*(?:des|der|im|in der|aus dem)?\s*", danach)
            gm = GESETZ_RE.match(danach, g.end()) if g else None
            herkunft = "dahinter"
            if not gm:
                satzanfang = max(zeile.rfind(z, 0, m.start()) for z in (". ", "? ", "! ", "|"))
                davor = zeile[satzanfang + 1:m.start()]
                alle = list(GESETZ_RE.finditer(davor))
                gm = alle[-1] if alle else None
                herkunft = "davor im selben Satz"
            if gm:
                slug, name = gesetz_zu(gm.group(1))
            else:
                slug, name, herkunft = None, None, None
            treffer.append({
                "wortlaut": (m.group(0) + (danach[:gm.end()] if gm and herkunft == "dahinter" else "")).strip(),
                "nummer": nr,
                "buchstabe": buchstabe,
                "zusatz": zusatz,
                "gesetz": name,
                "slug": slug,
                "herkunft": herkunft,
            })
    return treffer


def gib_fundstellen_aus(treffer):
    if not treffer:
        print("  keine gefunden — prüfen, ob jedes Rechtsinstitut verortet ist")
    for t in treffer:
        nummer = f"{t['nummer']}{t['buchstabe']}" if t["nummer"] else "?"
        print(f"\n  {t['wortlaut']}")
        print(f"    aufgelöst: Paragraf {nummer}"
              f"{' ' + t['zusatz'] if t['zusatz'] else ''}"
              f"{' ' + t['gesetz'] if t['gesetz'] else ''}")
        if t["herkunft"] == "davor im selben Satz":
            print("    Gesetz aus dem Satz davor zugeordnet — beim Nachlesen bestätigen")
        if t["nummer"] is None:
            print("    ACHTUNG: Nummer nicht auflösbar — Schreibweise prüfen")
        if not t["gesetz"]:
            print("    ACHTUNG: kein Gesetz genannt — Verortung unvollständig")
        elif t["slug"]:
            basis = f"https://www.gesetze-im-internet.de/{t['slug']}/__"
            print(f"    nachlesen: {basis}{nummer}.html")
            if t["nummer"] and t["buchstabe"]:
                reihe = "abcdefghi"
                i = reihe.find(t["buchstabe"])
                umfeld = [reihe[j] for j in range(max(0, i - 2), min(len(reihe), i + 3))
                          if j != i]
                nachbarn = [f"{t['nummer']}{b}" for b in umfeld]
            elif t["nummer"]:
                nachbarn = [t["nummer"] + d for d in (-2, -1, 1, 2)
                            if t["nummer"] + d > 0]
            else:
                nachbarn = []
            if nachbarn:
                print("    Nachbarnormen mitlesen — die falsche Fundstelle ist "
                      "fast immer eine davon:")
                for nb in nachbarn:
                    print(f"      {basis}{nb}.html")
        else:
            print("    kein bekanntes Kürzel — Fundstelle von Hand nachschlagen")


def main():
    if len(sys.argv) != 2:
        print("Aufruf: python3 fundstellen.py <prueffassung.md>")
        return 2
    text = unicodedata.normalize("NFC", open(sys.argv[1], encoding="utf-8").read())
    skript = hole_skript(text)

    print("FUNDSTELLEN IM SPRECHTEXT")
    gib_fundstellen_aus(fundstellen(skript))

    hinweise = hole_abschnitt(text, "Pr(?:ü|ue)fhinweise")
    print("\n\nFUNDSTELLEN IN DEN PRÜFHINWEISEN")
    if hinweise is None:
        print("  Abschnitt 'Prüfhinweise' fehlt")
    else:
        print("  Hier stehen die vollen Fundstellen — jede wird genauso nachgelesen.")
        gib_fundstellen_aus(fundstellen(hinweise))

    print("\n\nEINSCHLÄGIGKEIT")
    print("  Die Existenz einer Norm ist geprüft, sobald die Adresse abgerufen ist.")
    print("  Ob sie die behauptete Rechtsfolge trägt, ist damit nicht geprüft.")
    print("  Vorgehen steht in references/verwechslungsgefahr.md.")

    print("\n\nBELEGPFLICHTIGE AUSSAGEN")
    print("Jede dieser Aussagen braucht eine Quelle, bevor das Skript weitergeht.\n")
    n = 0
    for satz in saetze(skript):
        k = satz.lower()
        if zahlwort_vorhanden(satz) or any(
                re.search(r"\b" + w + r"\b", k) for w in BELEGWOERTER):
            n += 1
            print(f"  {n:2d}. {satz}")
    if n == 0:
        print("  keine gefunden")
    print(f"\n  Summe: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
