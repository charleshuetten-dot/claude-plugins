---
name: podcast-34d-pruefung
description: "Prüft eine fertige Folge des Lernpodcasts „Sachkunde im Ohr\" in drei Stufen — erst die Form (Umfang, Audio-Tags, Ziffern, Abkürzungen, Fragezeichen, Floskeln, Schachtelsätze), dann den Inhalt gegen die Primärquellen: jede Paragrafennennung wird gegen den Gesetzestext aufgelöst, jede Aussage über Deckung, Ausschluss, Obliegenheit oder Wartezeit gegen das Proximus-5-Bedingungswerk, jeder prüfungsrelevante Wert gegen die aktuelle Wertetabelle, und zuletzt die Einschlägigkeit: ist die genannte Norm überhaupt die richtige für diese Aussage, oder ist es die Nachbarnorm. Nutze diesen Skill IMMER, bevor ein Skript an Charles übergeben wird, und IMMER, wenn er ein Skript prüfen, gegenlesen, abnehmen, belegen oder auf Länge bringen lassen will — auch bei beiläufigen Formulierungen wie „passt das so\", „stimmt der Paragraf\", „schau mal drüber\", „ist das belegt\", „ist das die richtige Norm\", „kann das ins Studio\" oder „steht das wirklich so in den Bedingungen\"."
---

# Skriptprüfung

Charles ist der einzige Fachprüfer der Reihe, und der Inhalt wird vor Prüflingen
vorgetragen. Dieser Skill nimmt ihm zwei Dinge ab: das Zählen, das keine
Fachkenntnis braucht, und das Nachschlagen, das er sonst selbst machen müsste.

Was er behält, ist das Urteil. Der Skill legt jede Aussage neben ihre Quelle;
ob die Aussage in dieser Folge richtig gewichtet ist, entscheidet er.

Geprüft wird die **Prüffassung** mit den Sprecherkennungen. Die Regeln, gegen die
geprüft wird, stehen in `podcast-34d-skript`.

## Stufe 1 — Form

```
python3 scripts/pruefe_skript.py <datei.md>
```

Fehler beheben, ohne zu fragen; sie sind mechanisch und eindeutig. Hinweise
abwägen — ein langer Satz kann der richtige sein, wenn er laut trägt. Ändere
nichts, nur damit die Liste leer wird. Rückgabewert 1, solange Fehler offen sind.

| Fehler | Warum |
|---|---|
| Laufzeit unter zehn oder über zwanzig Minuten | Formatgrenze der Reihe |
| Mehr als acht Audio-Tags | Darüber wird die Betonung unruhig |
| Ziffern im Sprechtext | Werden falsch betont, auch Jahreszahlen |
| Abkürzungen und Symbole | Paragrafenzeichen, Prozent, Euro, Gesetzeskürzel |
| HOST-Block ohne Fragezeichen | Die steigende Betonung trägt den Sprecherwechsel — Ausnahmen: der Block bricht als Unterbrechung mit Bindestrich ab, oder er ist das Outro |
| Outro fehlerhaft | Kopfzeile **Outro:** ohne passenden Block oder umgekehrt, Outro nicht letzter Block, nicht HOST, nicht mit dem festen Anfang „Das war Sachkunde im Ohr. Was bei mir hängen bleibt:“, oder ohne Schlusssatz danach — das Vertonungsskript trennt den dritten Teil sonst nicht ab |
| KUNDE-Block ohne Kundenstimme in der Besetzungszeile, Stimme nicht aus dem Kundenpool, KUNDE-Block ohne Akzent-Tag am Anfang oder mit dem Akzent einer anderen Stimme | Das Vertonungsskript wählt die Stimme über die Besetzungszeile; ohne den passenden Akzent-Tag kommt der Dialekt nicht durch (Hörprobe 16. Dezember 2026) |
| Mehr als zwei Unterbrechungen | Darüber wird der Dialog unruhig |
| Füllfloskeln | Der hörbare KI-Klang |
| Pauschale Verortung | „Das steht im Gesetz" ohne konkreten Paragrafen |
| „Schuldfähigkeit" | Strafrechtlicher Begriff im Zivilrecht |
| Befehle in spitzen Klammern | Eleven v4 unterstützt kein SSML |
| Fehlender Kopf (Rahmenstoffplan, Besetzung, Rechtsstand) oder fehlende Prüfhinweise | Lieferformat unvollständig |

Hinweise: fehlendes Outro, Outro über dreißig Wörter, Audio-Tag im Outro,
Laufzeit ausserhalb des Zielkorridors, lange Sätze, Schachtelsätze,
GAST-Blöcke über zweihundert Wörtern, doppelte Sprecher, Sie-Verdacht,
Lautschrift, weder Gesetz noch Rechtsprechung genannt, mehr als drei
Paragrafennummern im Sprechtext, Kausalität ohne Verweis auf die Rechtsprechung.

Seit dem 16. Dezember 2026 kann in Fallfolgen ein Kunde oder eine Kundin als
dritte Stimme sprechen (Kennung KUNDE, Besetzungszeile `· KUNDE <Stimme> als <Figur>`,
Kundenpool Madeleine sächsisch, Bettina bayrisch, Maresi wienerisch, Markus
berlinerisch, Zerk fränkisch). Der
Akzent-Tag `[strong … accent]` am Blockanfang zählt nicht gegen das Budget von
acht Tags. In KUNDE-Blöcken entfällt die Fragezeichenregel und der Sie-Verdacht —
der Kunde siezt den Vermittler und spricht dialektgefärbt. Ob Fachbegriffe,
Beträge und Prüfungsstoff dort hochdeutsch geschrieben sind, prüft kein Skript;
das Prüfskript erinnert daran als Hinweis. Hinweis auch bei KUNDE-Blöcken über
sechzig Wörtern.

Seit dem 2. Dezember 2026 endet jede Folge mit Noras Outro: fester Anfang,
danach ein Schlusssatz, der je Folge wechselt. Der Schlusssatz steht nie von
selbst auf der Belegliste, ist aber belegpflichtig wie jeder andere Satz — er
darf nichts behaupten, was die Folge nicht gesagt und belegt hat. Von Hand in die
Belegtabelle aufnehmen.

Paragrafennummern gehören nur in den Sprechtext, wenn die Prüfung sie abfragt.
Die volle Fundstelle steht in den Prüfhinweisen — Stufe 2 prüft sie dort, nicht
nur im Sprechtext.

## Stufe 2 — Inhalt

Erst wenn Stufe 1 sauber ist. Sonst belegst du Sätze, die noch umgeschrieben
werden.

```
python3 scripts/fundstellen.py <datei.md>
```

Das Skript liest den Sprechtext **und die Prüfhinweise**. Es löst jede
Paragrafennummer auf — ausgeschrieben im Sprechtext, als Ziffer oder mit
Paragrafenzeichen und Absatz in den Prüfhinweisen —, ordnet das genannte Gesetz
zu, auch wenn es vor dem Paragrafen im selben Satz steht, nennt die Adresse zum
Nachlesen und listet darunter **jede belegpflichtige Aussage** — alles mit Zahl,
Frist, Betrag oder Paragraf.

Die Fundstellen des Skriptautors in den Prüfhinweisen sind genauso Arbeitsvorrat
wie der Sprechtext. Eine falsche Fundstelle steht meist dort, nicht im Ohr.

Diese Liste ist der Arbeitsvorrat. Jeder Eintrag bekommt eine Marke, und keine
Marke wird vergeben, ohne die Quelle **in diesem Lauf** gelesen zu haben.

| Marke | Bedeutung |
|---|---|
| **Belegt** | Quelle gelesen, Aussage deckt sich mit dem Wortlaut |
| **Abweichend** | Quelle gelesen, Aussage weicht ab — mit Fundstelle und richtiger Fassung |
| **Nicht gefunden** | In den Quellen nicht auffindbar |
| **Ausserhalb der Quellen** | Rechtsprechung oder Marktpraxis, nicht kodifiziert |

### Woher der Beleg kommt

**Gesetzestexte über das Netz, nicht aus dem Projektwissen.** Die
Gesetzesdateien im Projektwissen sind gescannte Bildseiten ohne Textebene — kein
Skript kann darin suchen, und sie altern still. Ruf stattdessen die Adresse ab,
die `fundstellen.py` zu jeder Fundstelle nennt; sie folgt dem Muster
`gesetze-im-internet.de/<kürzel>/__<nummer>.html` und liefert die amtliche
Überschrift und den Wortlaut. Prüfe drei Dinge: Gibt es den Paragrafen? Trägt er
die behauptete Überschrift? Deckt sein Wortlaut die Aussage im Skript?

**Bedingungen und Produktinhalte aus dem Proximus-5-Bedingungswerk:**

```
python3 scripts/bedingungswerk.py "Grundfähigkeit" --kontext 3
```

Das Werk liegt als durchsuchbare Textfassung im Projektwissen. Suche in der
**Bedingungssprache**, nicht in der Lehrbuchsprache — dort steht „Wartezeit" und
„Leistungsausschluss", nicht „Karenz". Findet ein Begriff nichts, mit einem
anderen suchen, bevor du „Nicht gefunden" vergibst.

**Prüfungsrelevante Werte aus der Wertetabelle, nie aus Proximus.** Das
Bedingungswerk hat Rechtsstand 2022 und sagt das selbst: Für Beträge und Grenzen
gilt die jeweils aktuelle Wertetabelle vor, nicht die dort abgedruckten Tarif-
und Betragsangaben. Wer eine Beitragsbemessungsgrenze aus dem Bedingungswerk
zieht, trägt eine veraltete Zahl vor.

### Was mit dem Ergebnis geschieht

Die Belegtabelle kommt in die **Prüfhinweise** der Prüffassung, nicht in den
Sprechtext. Sie ist das, was Charles beim Gegenlesen tatsächlich braucht: Aussage,
Marke, Fundstelle.

Zwei harte Regeln:

- **Kein „Nicht gefunden" geht weiter.** Die Aussage wird umformuliert, bis sie
  ohne die unbelegte Zahl auskommt, oder sie fällt raus. Eine Zahl, die niemand
  belegen kann, gehört nicht in ein Ohr, das in vier Wochen geprüft wird.
- **„Abweichend" wird nicht stillschweigend korrigiert.** Der Fund wird
  ausdrücklich gemeldet — die Abweichung kann ein Fehler im Skript sein oder ein
  Hinweis darauf, dass die Quelle sich geändert hat. Beides muss Charles sehen.

## Stufe 3 — Einschlägigkeit

Stufe 2 beantwortet: Gibt es die Norm, und passt ihr Wortlaut? Stufe 3
beantwortet die schwierigere Frage: **Ist es die richtige Norm für diese
Aussage?** Dafür gibt es kein Skript. Es gibt ein Verfahren, und das Verfahren
ist der ganze Punkt.

Lies `references/verwechslungsgefahr.md`, bevor du anfängst.

### Die Reihenfolge ist die Prüfung

Der Fehler, gegen den dieses Verfahren gerichtet ist, entsteht so: Im Skript
steht eine Behauptung mit einer Fundstelle, man liest die Norm und fragt sich,
ob sie passt — und findet fast immer, dass sie passt. Wer von der Behauptung
ausgeht, bestätigt sie. Deshalb wird andersherum gearbeitet:

1. **Norm zuerst lesen, Behauptung noch nicht ansehen.** Formuliere in einem Satz,
   was die Norm regelt, und benenne ihre Funktion — Anspruchsgrundlage,
   Zurechnungsnorm, Einschränkung oder Rechtsfolgennorm.
2. **Nachbarnormen mitlesen.** `fundstellen.py` gibt die Adressen aus. Eine
   falsche Fundstelle ist selten zufällig, sie ist meist die Nachbarnorm.
3. **Jetzt erst die Behauptung danebenlegen.** Trägt die Norm sie allein, oder
   braucht die behauptete Rechtsfolge noch eine zweite?
4. **Gegenprobe.** Nenne die Norm, die statt der genannten einschlägig sein
   könnte, und begründe in einem Satz, warum sie es nicht ist. Fällt dir keine
   ein, hast du Schritt zwei nicht gründlich gemacht.

| Marke | Bedeutung |
|---|---|
| **Einschlägig** | Wortlaut und Funktion tragen die Aussage |
| **Unvollständig** | Trägt einen Teil — die fehlende Norm wird benannt |
| **Nicht einschlägig** | Die richtige Norm wird benannt |
| **Streitig** | In der Literatur oder Rechtsprechung nicht einheitlich |

**Streitig geht nie in den Sprechtext.** Es geht in die Prüfhinweise, und Charles
entscheidet, welche Fassung vorgetragen wird.

### Wo dieses Verfahren schwach bleibt

Es prüft die Zuordnung, nicht die Auswahl. Eine Folge kann durchgehend
einschlägige Normen nennen und trotzdem am Prüfungsstoff vorbeigehen, weil die
entscheidende Norm gar nicht vorkommt. Das sieht nur, wer den Rahmenstoffplan und
die Prüfungspraxis kennt.

Ebenso wenig prüft es, ob eine Vereinfachung noch vertretbar ist. „Unter sieben
haftet nicht" ist im Ergebnis richtig und als Satz für das Ohr brauchbar — ob er
für die Prüfungsvorbereitung genügt oder gefährlich verkürzt, ist ein
didaktisches Urteil, kein juristisches.

Und die Marke **Einschlägig** ist nur so gut wie der Lauf, in dem sie vergeben
wurde. Sie ist eine begründete Einschätzung mit offengelegtem Weg, keine Freigabe.
Deshalb steht in der Belegtabelle nicht nur die Marke, sondern auch die
Gegenprobe aus Schritt vier — damit Charles in zwei Sätzen sieht, ob die Prüfung
gedacht oder nur abgehakt wurde.

## Was der Skill nicht kann

Er prüft **Belegbarkeit und Zuordnung, nicht die fachliche Freigabe**. Er
erkennt nicht, ob ein Beispiel die richtige Rechtsfolge trägt, ob eine
Vereinfachung didaktisch vertretbar ist, ob das Thema prüfungsrelevant ist oder
was ein Prüfungsausschuss in der mündlichen Prüfung hören will. Das bleibt bei
Charles.

Weitere Grenzen, die man kennen muss:

- Die Schachtelsatzprüfung arbeitet mit einer Wortliste und übersieht Formen, die
  nicht darauf stehen. Ein sauberer Durchlauf heisst nicht, dass jeder Satz
  sprechbar ist. Lies die kritischen Stellen laut.
- `fundstellen.py` erkennt Zahlwörter bis in die Tausender. „Millionen" und
  Bruchangaben löst es nicht auf und meldet die Nummer als unauflösbar — dann von
  Hand nachschlagen. Bei Aufzählungen wie „Paragrafen 823 und 826" erfasst es nur
  die erste Nummer; die weiteren von Hand ergänzen.

## Prüfset

Unter `evals/` liegen Testfälle aus Folge null mit eingebauten Fehlern: Form,
falsche Fundstellen in den Prüfhinweisen, Rechtsprechung einem Paragrafen
zugeordnet und eine unbelegte Zahl. Nach jeder Änderung an diesem Skill oder an
seinen Skripten werden sie erneut durchlaufen. Jeder Fehler, der in der Produktion
durchgerutscht ist, kommt dort als neuer Fall dazu.
- Eine Aussage ohne Zahl und ohne Paragraf steht nicht auf der Belegliste,
  obwohl sie falsch sein kann. „Der Versicherer kann kündigen" ist belegpflichtig
  und wird nicht gefunden. Ergänze solche Sätze von Hand.

Melde bei der Übergabe immer beides: was belegt wurde, und dass die fachliche
Prüfung damit nicht ersetzt ist.

## Neue Regeln aufnehmen

Fällt im Betrieb ein wiederkehrender Fehler auf, gehört er als Regel in die
Skripte, nicht in eine Merkliste. Die Listen am Kopf von `pruefe_skript.py` —
Abkürzungen, Floskeln, Nebensatzeinleitungen, falsche Rechtsbegriffe — und die
Gesetzesliste in `fundstellen.py` sind dafür da, erweitert zu werden. Was einmal
durchgerutscht ist, rutscht sonst wieder durch.

Ändert sich eine Regel der Reihe, wird sie in **beiden** Skills nachgezogen:
hier und in `podcast-34d-skript`.

## Wenn dieser Skill geändert wird

Die Quelle ist das Plugin `podcast-34d` im Repository `charleshuetten-dot/claude-plugins`
(Marktplatz charles-tools). Geändert wird dort, über einen Zweig und einen Pull
Request, und vor dem Merge laufen die Fälle unter `evals/`. Der Ordner
`Dozentur/Skills/podcast-34d-pruefung/` in OneDrive ist seit dem 1. Dezember 2026
nur noch Archiv und wird nicht mehr nachgezogen.
