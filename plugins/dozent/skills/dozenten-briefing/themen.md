# Themen

Diese Datei ist die einzige Stelle, an der Themen gepflegt werden. Sie
entscheidet, **was durchkommt** — das Quellenregister entscheidet nur, wo gesucht
wird.

**Grundsatz:** Sein Zuschnitt ist breit — alle Zielgruppen, beide Sparten,
Aufstiegsfortbildung bis Bachelor Professional. Deshalb filtert diese Datei
**nicht über Themenlisten, sondern über einen Relevanztest und eine Rangfolge.**
Eine Ausschlussliste allein würde hier nichts einfangen.

---

## Der Relevanztest

Vor jeder Aufnahme eines Punktes ins Briefing:

**Berührt es eines seiner Seminare, eine seiner Prüfungen, seinen Werkzeugbestand
oder seine Betriebe (Optima, SCC) — und zwar so, dass er nächste Woche anders
handeln oder anders unterrichten würde?**

Zweimal Nein heißt: raus. Auch wenn die Meldung interessant ist. Interessant ist
keine Kategorie.

---

## 1. Seminarlandschaft

Was er tatsächlich unterrichtet. Ein Thema wird stärker, je mehr dieser Felder es
berührt.

| Seminar | Themenfelder, die es speisen |
|---|---|
| **Fachwirt** (Finanzberatung, Versicherungen und Finanzen) | Aufstiegsfortbildung, Rahmenlehrpläne, Prüfungsordnungen, Fachsystematik breit |
| **Fachberater** (Finanzdienstleistungen) | Sachkunde, Beratungspflichten, Produktkunde |
| **Versicherungsfachmann** | IDD, Vermittlerrecht, Sparten, Beratungsdokumentation |
| **Ruhestandsplaner** | Altersvorsorge und Reform, Entnahme- und Auszahlphase, Sozialversicherungs-Rechengrößen, Steuer, Langlebigkeit |
| **Kommunikation** | Gesprächsführung, Didaktik, Rhetorik, KI in der Kommunikation |

**Folge für den Freitag:** Das Seminar „Kommunikation" ist der natürliche
Abnehmer des Didaktik- und Werkzeugteils. Werkzeuge, die dort einsetzbar sind,
haben Vorrang vor Werkzeugen, die nur seinen Schreibtisch entlasten.

## 2. Prüfungen und Ordnungen — höchste Priorität

Er prüft bei der IHK Köln und sitzt im DIHK-Ausschuss für den Rahmenlehrplan
„Bachelor Professional in Finanzberatung". Alles, was diese Ebene bewegt, hat
**Vorrang vor jeder anderen Meldung**:

- Sachkunde nach **§ 34d, § 34f, § 34i GewO** — Anforderungen, Prüfungsinhalte,
  Erlaubnistatbestände, Übergangsfristen
- **Fachberater Finanzdienstleistungen**, **Fachwirt Finanzberatung**,
  **Fachwirt Versicherungen und Finanzen** — Fortbildungsordnungen, Prüfungsteile
- Die daraus hervorgehenden **Bachelor-Professional-Abschlüsse** — Rahmenlehrpläne,
  DQR-Einstufung, Anerkennungsfragen, Durchlässigkeit zur Hochschule
- **Weiterbildungspflicht** nach § 34d Abs. 9 GewO und § 7 VersVermV, samt dem
  FAQ-Katalog von DIHK und BaFin

Solche Punkte kommen ins Briefing, auch wenn die Woche sonst voll war. Sie
verdrängen andere, nicht umgekehrt.

## 3. Dauerthemen

Werden unabhängig von der Nachrichtenlage verfolgt. Bewegt sich über Wochen
nichts, wird das gesagt — nicht mit Ersatzmeldungen aufgefüllt.

- **KI** — im Beratungsprozess, in der Prüfung, im Unterricht; Regulierung
  (KI-Verordnung, Aufsichtspraxis) ebenso wie Anwendung
- **Technische Entwicklung** in Vertrieb und Verwaltung — Datenzugang, Open
  Finance, Automatisierung von Beratungsstrecken
- **Software und Werkzeuge** — was er selbst nutzen oder im Seminar zeigen kann
- **Prompting und KI-Kompetenz** — als eigenes Handwerk und als
  Unterrichtsgegenstand: was eine Anweisung belastbar macht, wie sich ein
  Ergebnis prüfen lässt, wie man beides lehrt und abprüft. **Nicht als
  Trickliste** — einzelne Kniffe veralten mit dem nächsten Modell, die Fragen
  nach Kontext, Rolle und Prüfbarkeit nicht. Und nicht am Einzelprompt hängen
  bleiben: Der Hebel liegt bei ihm in dem, was dauerhaft steht — Skills,
  Projektanweisungen, Cockpit. Taucht KI-Kompetenz in Rahmenlehrplänen,
  Prüfungsteilen oder Sachkundeanforderungen auf, ist es kein Dauerthema mehr,
  sondern Abschnitt 2.
- **Leadership und Unternehmensplanung** — Führung, Nachfolge, Bestandsübergabe,
  Betriebsorganisation im Maklerbetrieb
- **Vertrieb und Vertriebsplanung** — Vergütung, Provisionsdebatte,
  Vertriebssteuerung, Aufsichtserwartungen an den Vertrieb
- **Anlagen** — Anlageberatung, Produktwelten, Kosten und Transparenz,
  Nachhaltigkeitsabfrage
- **Altersvorsorge und Ruhestandsplanung** — Reformvorhaben, geförderte Produkte,
  Entnahme- und Auszahlphase, Sozialversicherungs-Rechengrößen, Besteuerung

## Werkzeuge — Vorrangregel für den Freitag

**Die Tool-Liste in BRUCE ist die maßgebliche Liste**, samt Beiträgen, Abos und
Laufzeiten. Sie geht jeder anderen Quelle vor: Was ein Newsletter, ein Anbieter
oder eine Fachquelle empfiehlt, wird gegen diesen Bestand geprüft — nicht
umgekehrt. Hier steht bewusst keine Kopie der Liste, weil sie sonst veraltet.

**So liest du den Bestand:** über den Cloudflare-Connector, nur lesend, mit
`d1_database_query` auf die Datenbank `cockpit`
(database_id `a597235e-c1bc-487e-aa0d-4336094ea430`):

```sql
SELECT name, kategorie, tarif, intervall, ablauf, notiz FROM tool WHERE genutzt = 1 ORDER BY name
```

Nur diese eine Abfrage, nie schreiben. Ist der Connector nicht da oder die
Abfrage schlägt fehl, prüf ersatzweise die Werkzeuge aus dem Abschnitt
„Konnektoren, Skills und Plugins" und sag im Briefing, dass der Bestand nicht
lesbar war.

### Die Stack-Spur (jeden Freitag)

Für jedes genutzte Werkzeug aus BRUCE prüfen, was sich seit der letzten Ausgabe
geändert hat — an der Herstellerquelle (Changelog, Release Notes, Hilfecenter,
Preisseite), nicht an Berichten darüber:

- **Neue Funktionen und Modelle**, die einen seiner Vorgänge verändern
- **Preis- und Tarifänderungen**, besonders bei Bildungstarifen (Notion, Replit,
  Descript, Wispr Flow) und bei Jahresabos mit nahem Verlängerungsdatum
  (Spalte `ablauf` — liegt es in den nächsten 60 Tagen, gehört der Hinweis in die
  Stack-Liste)
- **Wegfall, Abkündigung, Sicherheits- oder Datenschutzthemen**
- **Neue oder geänderte Konnektoren**, die zwei seiner Werkzeuge verbinden

Tools mit Häkchen bei `connector` oder `skill` haben Vorrang, weil dort jede
Änderung unmittelbar seine Abläufe berührt.

### Die Praxis-Spur

Belegte Anwendungsfälle zu seinen Werkzeugen: wer setzt das wie ein, mit welchem
Ergebnis. Bevorzugt aus Erwachsenenbildung und Hochschule, aus dem Finanz- und
Versicherungsvertrieb und aus kleinen Maklerbüros. Ein Fall zählt nur mit
benannter Organisation oder Person, Datum und nachvollziehbarem Ablauf.
Herstellerfallstudien sind erlaubt, aber als solche zu kennzeichnen. „10 Wege,
wie du …"-Listen sind kein Praxisfall.

### Die KI-Spur — Schwerpunkt Lehre

Was sich in der KI-Welt bewegt, gefiltert auf zwei Fragen: Was ändert sich daran,
wie er unterrichtet und prüft? Und was müssen seine Teilnehmenden darüber wissen?
Dazu gehören neue Modelle und Funktionen der großen Anbieter, KI-Verordnung und
Aufsichtspraxis, Studien zu Lernen mit KI, Prüfungsformen im Zeitalter von KI,
KI-Kompetenz in Lehrplänen. Reine Benchmark-Meldungen und Finanzierungsrunden
fliegen raus.

Die Kategorien des Stapels: KI & Assistenz · Unterlagen & Design · Seminar &
Interaktion · Video & Audio · Microsoft & Office · Buchhaltung & Steuern · Web &
Hosting · Reise & Logistik.

Ein Werkzeug kommt nur ins Briefing, wenn es:

- **eine dieser Kategorien besetzt** — alles andere ist Zerstreuung;
- **einen Vorgang ersetzt, statt einen hinzuzufügen.** Die Leitfrage ist nicht
  „ist das neu", sondern „was fliegt dafür raus". Ab einem gewissen Punkt kostet
  zusätzliche Software netto Zeit, auch wenn jedes einzelne Stück gut ist;
- **sich gegen ein bestehendes Abo rechnet.** BRUCE führt die Beiträge mit,
  also gehören die Kosten in den Vorschlag. Ein weiteres Abo ohne genannten Preis
  ist kein Vorschlag, sondern Werbung.

**Und als Ablauf, nicht als Produktnennung.** Ein empfohlenes Werkzeug wird in
Schritten gezeigt — vom Ausgangsmaterial bis zum fertigen Ergebnis, mit seinem
tatsächlichen Bestand. Aufwand und Ersparnis beziffern, statt „spart Zeit" zu
behaupten.

### Konnektoren, Skills und Plugins

Dieselbe Vorrangregel, nur schärfer: **Berichtet wird über seinen Bestand, nicht
über das Verzeichnis.** Verbunden sind unter anderem Microsoft 365, Google Drive,
Google Kalender, Gmail, Notion, GitHub, Netlify, Canva, Adobe, Gamma,
ElevenLabs, Wispr Flow, Context7, Semrush, PayPal, Cloudflare und BRUCE (eigener
Connector, Stand 10.12.2026). Supabase läuft nur noch als lokaler
MCP-Server in Claude Code, nur lesend und je Projektordner. Als Skills laufen
unter anderem `ablage`, `dozenten-briefing`, `dozenten-reiseplanung`,
`seminar-recherche`, `fragenset-ablage`, `projektgedaechtnis`, `posteingang`,
`terminanfragen`, `cockpit-ui`, `podcast-34d-pruefung`, `podcast-34d-skript`,
`frmd-bildoptimierung`, `git-hygiene` und `pdf-zu-markdown`. Eigene Plugins
liegen im Marktplatz `charles-tools` (Repository `charleshuetten-dot/claude-plugins`).

Eine Meldung kommt durch, wenn sie an einem dieser Einträge etwas ändert — neue
Schreibrechte, neue Funktion, Wegfall, Preisänderung. Ein Neuzugang im
Verzeichnis kommt nur durch, wenn er eine der Stapelkategorien besetzt **und**
einen Vorgang ersetzt.

**Woher Neuzugänge stammen dürfen:** Anthropics offizielles Verzeichnis und der
offizielle Plugin-Marktplatz, Herstellerseiten und Repositories mit datiertem
Commit. Funde aus Instagram, Foren und Newslettern kommen über
`Dozentur/Newsletter/Funde.md` herein und werden an dieser Herkunft geprüft,
bevor sie ein Urteil bekommen. Skills nur aus vertrauenswürdiger Quelle und erst
nach Lesen der `SKILL.md` — Snyk hat in „ToxicSkills" schädliche Skills gefunden.

**Keine Rangliste.** Ein „Top 3 der Woche" veröffentlicht Anthropic nicht; jede
Auswahl in Ranglistenform wäre erfunden. Ebenso wenig zählen die kursierenden
Community-Verzeichnisse und „Top 10"-Listen als Beleg — sie sind Affiliate- und
Suchmaschinenware. Beleg ist das Verzeichnis mit Aufnahmedatum oder der datierte
Commit.

## 4. Zielgruppen

**Alle.** Makler, Ausschließlichkeit, Bank- und Sparkassenvertrieb, Angestellte,
Auszubildende, Führungskräfte.

**Folge:** Bei strittigen Themen wird nicht eine Seite referiert. Provisionsfrage,
Erlaubnistatbestände, Level Playing Field — beide Lager kommen vor, weil beide bei
ihm im Raum sitzen. Siehe die Verbandsregel in `quellen.md`.

## 5. Was rausfliegt

Von ihm bestätigt. Fliegt raus, ohne Rückfrage:

- **Personalien und Karrieremeldungen** — wer wo Vorstand wird
- **Produkt-Rankings, Awards, Servicewertungen** einzelner Anbieter
- **Anbieter-PR** ohne Regeländerung dahinter
- **Tagesaktuelles Börsengeschehen**, Kurse, Marktkommentare
- **Einzelne Tarifvergleiche** ohne systematische Aussage
- **Reine Ankündigungen** ohne Datum oder Wirkung
- **Software-Angebote und Rabattaktionen** als eigene Rubrik. Ein Preis gehört in
  den Vorschlag, aber ein Nachlass allein macht kein Werkzeug tauglich. Deal-
  und Angebotsseiten sind provisionsfinanziert und damit kein Beleg.

## 6. Arbeitswelt Optima und SCC — Freitagsspur

Seit 10.12.2026 auf seinen Wunsch eine eigene Spur (hebt den früheren Ausschluss
auf). Die **Optima Gruppe AG** ist ein kleines Maklerunternehmen: wenige
Mitarbeitende, Kundenberatung und Schadenbearbeitung, ein Teil Gewerbekunden,
Baufinanzierung über den Geschäftspartner. Systeme: Blau Direkt mit dem MVP
AMEISE als Plattform und Kundenverwaltung, DATEV, Microsoft 365. Offene Lücke:
keine Kennzahlenauswertung. Dazu Gremienarbeit einer AG (Aufsichtsrat,
Hauptversammlung).

Durch kommt, was dort einen Vorgang ersetzt oder verbessert:

- KI in Beratungsdokumentation, Schadenmeldung und -bearbeitung,
  Kundenkommunikation, Bestandsauswertung
- Neuerungen bei Blau Direkt und AMEISE (Schnittstellen, KI-Funktionen, Preise)
- KI-Verordnung, Datenschutz und Aufsichtserwartungen beim KI-Einsatz im
  Vermittlerbetrieb — die Pflichten des Betriebs, nicht die Theorie
- Kennzahlen und Dashboards für kleine Maklerbetriebe

Die **SCC Service Center GmbH** gibt ihren Kundenbestand zum Jahreswechsel ab.
Für sie zählt nur, was die verbleibende Abrechnung und das Seminargeschäft
berührt. Keine Werkzeugvorschläge, die sich nur über den SCC-Bestand rechnen.

**Keine Kundendaten, keine Namen von Kunden** — auch nicht als Beispiel.

---

## Rangfolge bei Platzmangel

**Dienstag** — passt nicht alles in 600 bis 800 Wörter, wird in dieser
Reihenfolge entschieden:

1. Prüfungen, Sachkunde, Fortbildungsordnungen (Abschnitt 2)
2. Verbindliche Rechtsänderungen mit Datum, die ein Seminar berühren
3. Dauerthemen mit echter Bewegung
4. Alles Übrige

**Freitag** — passt nicht alles in 900 bis 1.200 Wörter:

1. Änderungen an seinem Stack, die einen laufenden Vorgang brechen oder Geld
   kosten (Wegfall, Preiserhöhung, nahe Verlängerung)
2. KI-Meldungen mit Wirkung auf Prüfung oder Unterricht
3. Belegte Praxisfälle zu seinen Werkzeugen
4. Was in der Optima trägt
5. Neue Funktionen in seinem Stack ohne Handlungsdruck
6. Neue Werkzeuge
