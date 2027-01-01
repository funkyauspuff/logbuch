# Logbuch – Anforderungen für die Wissensbasis

Stand: 31. Dezember 2026, vierte Fassung (nach Stufe 2 und der Durchsicht des vollständigen Notion-Exports). Grundlage: Gespräch und Notion-Exporte (Calendula officinalis,
Pleurotus ostreatus, Ocypus olens, Indikatorpflanzen und Seiten über Töpfe).

## Ziel

Das Logbuch wächst von einem Beobachtungstagebuch zu einer Sammlung über Lebewesen,
Orte, Zusammenhänge und gemeinsame Projekte. Notion wird einmal importiert; danach wird im Logbuch weitergeschrieben.
Es bleibt privat, offline, ohne Server, und das Archiv bleibt für Mensch und Maschine lesbar.
Der Grundsatz gilt weiter: Beobachtung und Deutung bleiben getrennt.

**Haltung der Seiten:** Was auf einer Seite steht, ist kein gesichertes Wissen, sondern Gelesenes
aus Quellen, mit Datum. Es kann unvollständig sein und sich ändern; eine heute als essbar
beschriebene Art kann morgen als bedenklich gelten. Die App zeigt deshalb bei jeder Seite,
woher der Text stammt und wann er zuletzt geprüft wurde, und sie verwendet keine wertenden
Schubladen wie „Nützling“ oder „Schädling“. Beziehungen zwischen Arten werden beschrieben,
nicht bewertet.

## Begriffe

| Begriff | Bedeutung | Beispiel aus Notion |
|---|---|---|
| **Beobachtung** | Ein Eintrag mit Zeit, Ort und Wahrnehmung (gibt es schon) | Eine Amsel singt auf dem Dach |
| **Seite** | Eine Seite über etwas, worüber man liest und lernt; Gelesenes mit Quellen (Name des Reiters noch offen) | Calendula officinalis |
| **Gruppe** | Art der Wissensseite; bestimmt die Vorlage | Pflanze, Pilz, Insekt, Vogel, Tier, Thema |
| **Vorlage** | Überschriften und Felder, mit denen eine neue Seite einer Gruppe beginnt | „Essbarkeit“, „Standort“, „Vermehrung“ bei Pflanzen |
| **Bekannter Ort** | Ein benannter Ort, der über Jahre Beobachtungen sammelt | ein Topf auf der Terrasse, ein Totholzstamm |
| **Tätigkeit** | Etwas, das zu bestimmten Monaten passiert, frei benannt | Aussaat März–April, Ernte Oktober–März |
| **Projekt** | Ein gemeinsames Vorhaben mit Text, das Orte, Arten, Seiten und Beobachtungen bündelt | z. B. „Terrasse als Polykultur“ |

## Anforderungen

### A. Wissensseiten
- A1. Seiten gibt es für Lebewesen (Pflanzen, Pilze, Insekten, Vögel, Tiere, Fische; weitere Gruppen frei anlegbar)
  und für Themen (Boden, Zusammenhänge, z. B. Indikatorpflanzen).
- A2. Jede Seite hat: Titel (meist wissenschaftlicher Name), deutschen Namen, Gruppe, Tags,
  freie Felder (wie Notion-Eigenschaften, z. B. „Indikator“, „Quelle“), Tätigkeiten mit Monaten,
  einen Text in Markdown und Fotos.
- A3. Eine neue Seite beginnt mit der Vorlage ihrer Gruppe. Leere Abschnitte sind erlaubt und
  werden beim Lesen ausgeblendet.
- A4. Vorlagen sind anpassbar: Überschriften hinzufügen, umbenennen, entfernen, umsortieren.
  Eine Änderung der Vorlage verändert bestehende Seiten nicht; dort lässt sich eine fehlende
  Überschrift mit einem Tipp nachtragen.
- A5. Für Vögel, Tiere und Insekten gibt es neue Vorlagen (Vorschlag unten), die ihr anpasst.
- A6. Seiten verlinken einander (wie Notion-Links). Ein Link auf eine noch nicht vorhandene
  Seite bleibt als Name stehen und kann später angelegt werden.
- A7. Seiten sind über Tags, Gruppe und Volltext durchsuchbar.
- A9. Herkunft: Jede Seite zeigt ihre Quellen und „zuletzt geprüft am“. Eigenschaften wie „essbar“
  erscheinen als „laut Quellen, Stand …“, nicht als Tatsache.
- A10. Bearbeiten geschieht abschnittsweise: eine Überschrift antippen und nur deren Text ändern.
- A8. Markdown wird lesbar dargestellt: Überschriften, Listen (verschachtelt), fett/kursiv,
  Links, Bilder, Tabellen, Zitate, Hinweiskästen (Notion `<aside>`), Trennlinien.

### B0. Beobachtungen bleiben
- B0. Die bisherigen Beobachtungen bleiben unverändert erhalten und vollständig: freie Beobachtung
  und Deutung, Fotos, Ton, Video, an jedem Ort, auch an unbekannten. Sie bekommen zusätzlich
  die Möglichkeit, Arten, einen bekannten Ort und Projekte zu verknüpfen.

### B. Art markieren (schneller Eintrag)
- B1. Die Taste unten rechts bietet: **Art markieren**, **Beobachtung**, **Wissensseite**.
- B2. Art markieren: Art aus einer durchsuchbaren Liste wählen; Zeit, Ort und (wenn Netz) Wetter
  kommen automatisch; optional Foto oder kurze Notiz. Zwei Tipps im besten Fall.
- B3. Ist die Art noch unbekannt, wird sie direkt aus der Suche als neue Seite angelegt
  (zunächst nur mit Namen) und markiert.
- B4. Eine Markierung ist eine Beobachtung mit Verweis auf die Art. Sie erscheint in den
  Einträgen, auf der Karte und auf der Seite der Art („wo und wann gesehen“).
- B5. Auch normale Beobachtungen können mit einer oder mehreren Arten verknüpft werden.

### C. Jahresübersicht (Kalender)
- C1. Monat wählen (Standard: aktueller Monat).
- C2. Modi wählbar: alle Tätigkeiten, die in den Seiten vorkommen (Aussaat, Ernte, Rückschnitt,
  Blüte, Fruchtkörper …), einzeln oder mehrere.
- C3. Filter nach Tags und Gruppe.
- C4. Für alle Modi gibt es eine **Liste**: welche Arten in diesem Monat diese Tätigkeit haben,
  mit Sprung zur Seite.
- C6. Zusätzlich auf der Karte: wo diese Arten markiert oder beobachtet wurden und an welchen
  bekannten Orten sie wachsen, z. B. „was ist im Oktober wo zu ernten“.
- C5. Zusätzlich: was in diesem Monat in früheren Jahren beobachtet wurde (aus den Einträgen).

### D. Bekannte Orte (Stufe 3, umgesetzt)
- D1. Ein bekannter Ort hat Namen, optional Koordinaten, Beschreibung, Felder (z. B. Abmessungen,
  Substrat), Fotos und verknüpfte Arten („Bepflanzung“, „Bewohner“).
- D2. Beobachtungen lassen sich einem bekannten Ort zuordnen; beim Eintragen schlägt die App
  bekannte Orte in der Nähe vor.
- D3. Die Seite eines Ortes zeigt alle Beobachtungen als Zeitleiste, nach Jahr und Jahreszeit
  gruppiert, damit man z. B. verschiedene Sommer vergleichen kann.
- D4. Bekannte Orte sind auf der Karte als eigene, filterbare Ebene sichtbar.
- D5. Ein Ort ist „drinnen“ oder „draußen“ und kann in einem anderen liegen (Topf auf der
  Terrasse, Untertopf im Topf). Koordinaten sind freiwillig; fehlen sie, gilt die Stelle des
  übergeordneten Ortes, sonst erscheint der Ort nur in Listen (z. B. Zimmerpflanzen).
- D6. Die Bepflanzung ist zeitlich: Durchgänge wie „2024 Sommer“ oder „2024/2025 Winter“ stehen
  als Überschriften im Text, mit `[[Art]]`-Links, Fotos und Notizen (Ernte, mögliche Polykultur).
  Die Zeitleiste zeigt Durchgänge und Beobachtungen zusammen, nach Jahreszeit.
- D7. Fotoreihe: alle Fotos eines Ortes und seiner Beobachtungen nach Datum, zum Vergleichen
  über die Zeit (wie eine Notion-Seite „im Verlauf“ mit Fotos je Monat).
- D8. Orte sind eigene Dokumentation, kein Gelesenes: eigener Bereich auf der Startseite, nicht in
  „Gelesen“. Gelesene Ratschläge auf einer Ortsseite bleiben als Text mit ihrer Quelle stehen.
- D9. Arten wissen, wo sie stehen: die Seite einer Art nennt ihre Orte, „Möglichkeiten im Monat“
  zeigt „an …“, und der Monatsmodus der Karte zeigt die Orte (C4: was ist im Oktober wo zu ernten).

### I. Startseite (ersetzt den Reiter „Einträge“)
- I1. Die Startseite gibt einen geordneten, schnellen Überblick über alles und ist der Ankerpunkt
  der App. Reiter: **Start**, Karte, Gelesen, Jahr; Archiv im Menü oben rechts.
- I2. Oben eine Suchleiste über alles: Beobachtungen, Seiten in Gelesen (später Orte und Projekte).
  Wer weiß, was er sucht, kommt von hier mit wenigen Tipps hin. Tags werden beim Tippen
  vorgeschlagen (siehe K).
- I3. Darunter aufklappbare Bereiche; welche offen sind, merkt sich das Gerät:
  - **Möglichkeiten im <Monat>**, unterteilt in **Säen**, **Ernten** und **Beobachten**
    (z. B. Blüte, Fruchtkörper, Brutzeit), mit Sprung zur Seite.
  - **Beobachtungen**: alle Einträge, neueste zuerst, mit Filtern. Über die Startseite müssen
    **alle** Einträge erreichbar sein (weiterblättern statt abschneiden).
  - **Gelesen**: nach Gruppen geordnet (Pflanze, Pilz, Insekt …) mit Anzahl; aufklappbar bis zur Seite.
  - später **Orte** und **Projekte**.
- I4. Welche Tätigkeit zu Säen, Ernten oder Beobachten gehört, ist anpassbar
  (Vorschlag: Aussaat und Pflanzen → Säen; Ernte → Ernten; alles andere → Beobachten).
  Die Zuordnung reist im Archiv mit, damit beide Geräte dasselbe zeigen.

### J. Karte als Ort der Orientierung
- J1. Die Karte lässt sich über Tags und Kombinationen von Tags filtern (alle gewählten müssen
  zutreffen).
- J2. Zusätzlich zu den selbst vergebenen Tags gibt es **abgeleitete Tags**, die die App bei jedem
  Filtern selbst bildet und nicht speichert (so veralten sie nie):
  - für jede Beobachtung `beobachtung`, für Markierungen zusätzlich `markierung`;
  - für verknüpfte Arten deren Gruppe (`pflanze`, `pilz`, `insekt` …), `art`, und die Tags der
    Art-Seite (z. B. `essbar`). So zeigt „essbar + pilz“ auf der Karte, wo essbare Pilze gesehen
    wurden;
  - später `ort` und `projekt`.
  Abgeleitete Tags sind in der Auswahl als solche erkennbar.
- J3. Monatsmodus auf der Karte: wo Arten markiert oder beobachtet wurden, die im gewählten Monat
  eine Tätigkeit haben (z. B. „Ernten im Oktober“). Entspricht C6.
- J4. Punkte unterscheiden sich nach Art des Eintrags (Beobachtung, Markierung, später Ort).

### K. Tags schneller eingeben
- K1. In allen Suchleisten (Start, Karte, Gelesen) erscheinen beim Tippen passende Tags als
  Vorschläge in einem Auswahlmenü; ein Tipp setzt den Tag als Filter.
- K2. In Tag-Feldern (Beobachtung, Kopf einer Seite) werden vorhandene Tags beim Tippen
  vorgeschlagen, damit keine Doppelungen durch Tippfehler entstehen (z. B. „growzellt“).

### H. Projekte (Stufe 5, umgesetzt)
- H1. Ein Projekt hat Titel, Text (abschnittsweise bearbeitbar), Tags und verknüpfte Orte, Arten
  und Seiten.
- H2. Beobachtungen von verschiedenen Orten lassen sich einem Projekt zuordnen; das Projekt zeigt
  sie als Zeitleiste und auf einer Karte.
- H3. Die Projektliste ist durchsuchbar; abgeschlossene Projekte lassen sich ausblenden.
- H4. Aufgaben sind Teil von Projekten: Checklisten im Projekttext (`- [ ] Topf umsetzen`), die
  die App zum Abhaken zeigt. Keine eigene Aufgabenverwaltung, kein Nachbau von Notion.

### E. Zusammenarbeit und Archiv
- E1. Wissensseiten, Vorlagen und Orte sind Teil des Archivs und werden beim Zusammenführen
  über ihre id erkannt.
- E2. Wurde dieselbe Seite (oder dasselbe Projekt) auf zwei Geräten geändert, erscheint ein
  Hinweis, und man führt die Fassungen selbst zusammen: Abschnitt für Abschnitt nebeneinander,
  mit markierten Unterschieden bis auf Zeilenebene; je Abschnitt „meine“, „deine“ oder „beide“
  wählbar. Bis dahin wird die neuere angezeigt.
- E2a. Beide Ausgangsfassungen bleiben im Verlauf der Seite erhalten, auch nach dem Zusammenführen.
- E2b. Verknüpfungen (welche Beobachtung zu welcher Art, welchem Ort, welchem Projekt gehört)
  werden als Mengen zusammengeführt und brauchen keine Entscheidung; nur Texte können kollidieren.
- E3. Das Archivformat wird erweitert, nicht ersetzt: neue Abschnitte `seiten`, `vorlagen` und
  `projekte`; Beobachtungen bekommen optional `arten`, `ort_seite` und `projekte`. Alte Archive bleiben lesbar.
- E4. Seiten werden zusätzlich als einzelne Markdown-Dateien ins Archiv gelegt
  (`seiten/<gruppe>/<titel>.md`), lesbar ohne App und wieder in Notion importierbar.
- E5. Auszüge können Wissensseiten enthalten (ohne Orte und Namen, wie bisher wählbar).
  *Umgesetzt mit Stufe 3:* Häkchen „Verknüpfte Seiten aus Gelesen mitgeben“, ohne Verlauf;
  bekannte Orte gehen nie mit, `ort_seite` nur, wenn der Ort mitgegeben wird.

### F. Notion-Import (Stufe 4, umgesetzt)
- F1. Import eines Notion-Exports „Markdown & CSV“ als ZIP.
- F2. Eigenschaften am Seitenanfang (`Tags:`, `Aussaat:`, `Ernte:`, `Indikator:`, `URL:` …) werden
  zu Tags, Tätigkeiten und freien Feldern. Monatsnamen werden erkannt, egal in welcher Reihenfolge.
- F3. Notion-Links (`app.notion.com/p/…-<id>`) werden zu Links zwischen Seiten.
- F4. Bilder aus dem Export werden übernommen.
- F5. Seiten über Töpfe werden zu bekannten Orten; ihr Text (Durchgänge, Zwischenberichte) bleibt
  vollständig als Text erhalten.
- F6. Ein erneuter Import erkennt bereits importierte Seiten an der Notion-id und doppelt nichts.

**Was der vollständige Export zeigt** (Durchsicht am 31.12.2026, nur lokal, nichts davon im Repo):
rund 170 Seiten im Wissensbereich, davon etwa 100 Arten, 16 Töpfe und 50 weitere Seiten (Themen,
Kalender, Sammlungen); etwa 60 eingebettete Fotos, 7 PDFs, eine ZIP-Datei. Daneben veraltete
Projekte und Aufgaben sowie Notion-Beispielseiten. Die Exporte sind Deflate-ZIPs mit UTF-8-Namen.

- F7. Auswahl vor dem Import: Die App zeigt alle gefundenen Seiten nach Bereichen (Arten, Orte,
  Themen, Sonstiges) mit Häkchen; Haken = wird übernommen. Seiten, die nicht zum Garten gehören,
  lässt man einfach ohne Haken.
- F8. Gruppe aus der Übersichtsseite: Notion ordnet die Links unter Überschriften (Pflanzen mit
  Bodendecker, Krautige, Wurzelgemüse, Gräser, Sträucher, Bäume; Tiere; Insekten; Echte Pilze;
  Töpfe). Daraus folgen Gruppe bzw. Ort und die Wuchsform als Feld; im Auswahlschritt änderbar.
- F9. Eigenschaften: `Aussaat`, `Ernte`, `Blütezeit` → Tätigkeiten; Werte, die keine Monate sind,
  werden als Feld übernommen und im Bericht genannt. `Tags`: Pflanzenfamilien (Endung -aceae) →
  Feld „Familie“, der Rest → Tags in Kleinbuchstaben. `Indikator` → Feld. Die Topf-Eigenschaft
  einer Art: Namen bekannter Orte → Verknüpfung Art ↔ Ort, andere Werte → Tags. `Erstellt am` →
  Erstelldatum. `Verantwortliche/-r` → Autor; Notion-Kontonamen werden im Import Namen im
  Logbuch zugeordnet.
- F10. Quellen: Nur etwa ein Viertel der Artseiten hat einen gefüllten Abschnitt „Quellen“.
  Der Text bleibt unverändert; Seiten ohne Quellen zeigen „Quelle nicht angegeben“.
- F11. Arten, die in Notion im Ordner eines Topfes liegen, werden mit diesem Ort verknüpft,
  nicht anders gruppiert. Topf-Seiten mit Durchgängen werden Orte mit Zeitleiste (D6).
- F12. Anhänge: Fotos → Fotos der Seite (verkleinert wie sonst). PDFs und andere Dateien →
  neuer Anhangtyp „Datei“ an der Seite, der im Archiv mitreist.
- F13. Der Import läuft vollständig im Browser, Datei für Datei mit Fortschritt; der Export
  verlässt das Gerät nicht. Testdaten im Repo sind erfundene Seiten im Notion-Format.
- F14. Alte Projekte und Aufgaben: Häkchen im Import, standardmäßig aus. Mit Haken werden sie
  Seiten in einem eigenen Bereich „Aus Notion“ (über die Suche auffindbar, nicht in Gelesen),
  damit nichts verloren geht, woran sich jemand erinnern möchte.

### G. Qualität
- G1. Jede Stufe kommt mit automatischen Tests (Python, pytest + Playwright), die ihr selbst
  laufen lassen könnt: `pytest tests/`.
- G2. Bestehende Funktionen (Beobachtungen, Karte, Archiv, Auszug) werden bei jeder Stufe mitgetestet.
- G3. Weiterhin eine Datei, keine Abhängigkeiten, offline nutzbar.

## Nach dem ersten echten Import (1. Januar 2027)

Rückmeldungen nach dem Import des Notion-Exports, umgesetzt:

- P1. Auf der Startseite sind die Gruppen in Gelesen nach dem Feld „Familie“ unterteilt, sobald
  eine Seite der Gruppe eine Familie hat; der Rest steht unter „Familie nicht eingetragen“. Das gilt
  für alle Gruppen: Pilze haben Familien genauso (z. B. Pleurotaceae), Insekten auch (…idae).
- P2. Der Reiter „Gelesen“ dient dem Pflegen: Lückenlisten „ohne Familie“, „ohne Ernte“ (Pflanzen
  und Pilze), „ohne Foto“, „ohne Quelle“, „nie geprüft“ mit Anzahl. Antippen öffnet die Seite im
  Bearbeiten, bei Familie und Ernte direkt im Kopf mit dem fehlenden Feld. So lässt sich Stück für
  Stück nachtragen. Der Kopf schlägt fehlende Felder der Vorlage vor, bei Lebewesen immer „Familie“.
- P3. Titelbild: oben auf jeder Seite als Banner, wählbar beim Bearbeiten („Als Titelbild“), sonst
  das erste Foto; bei Orten sonst das neueste Foto einer Beobachtung dort. Notion-Titelbilder
  (Cover) stehen nicht im Markdown-Export; Bilder oben im Text kamen als Fotos mit.
- P4. Abschnitte lassen sich beim Bearbeiten mit ↑ ↓ verschieben, samt Unterabschnitten und nur
  innerhalb ihres übergeordneten Abschnitts.
- P5. Orte ohne Koordinaten: „Hier messen“ und „Von Hand eintragen“ direkt auf der Ortsseite.
- P6. Die Sicherung ist mit dem Import etwa 68 MB groß; allein eine einzelne angehängte ZIP-Datei
  macht rund 15 MB aus. Dateien zeigen ihre Größe und lassen sich entfernen.

- P7. Projekte zeigen nur ausdrücklich zugeordnete Beobachtungen (im Editor unter „Projekte“ oder
  über „Beobachtung zum Projekt“), nicht automatisch alles an ihren Orten. Aufgaben sind Listenpunkte
  mit Kästchen im Text und lassen sich direkt beim Lesen abhaken, auf jeder Seite.
- P8. Auswahllisten: benannte Listen mit Werten zum Antippen (wie Mehrfachauswahl in Notion),
  festlegbar in Vorlagen („Name: Wert, Wert“ je Zeile) und auf jeder Seite um Listen und Werte
  erweiterbar; neue Werte stehen danach überall zur Wahl. Sie wirken als Tags `name:wert`.
  Vorhandene Textfelder mit Komma-Werten lassen sich in der Vorlagen-Übersicht umwandeln, auf allen
  Seiten und in den Vorlagen; neue Notion-Importe machen Mehrfachwerte gleich zu Listen. Beim Tippen
  schlagen Listennamen und Werte Vorhandenes vor (mit Anzahl); eine andere Schreibweise eines
  vorhandenen Werts („lehmig“ statt „Lehmig“) wählt den vorhandenen statt einer Doppelung.
- P9. Fotos im Text: „Foto einfügen“ beim Bearbeiten eines Abschnitts setzt ein vorhandenes oder
  neues Foto an die Stelle des Cursors. Der Notion-Import lässt Bilder jetzt an ihrer Stelle.
- P10. Inhaltsverzeichnis oben; beim Hochscrollen unterhalb erscheint „↑ Inhalt“.
- P11. Inhaltsverzeichnis auf jeder Seite mit Abschnitten, mit allen drei Ebenen, einklappbar.
  Beim Bearbeiten zeigt es auch leere Abschnitte.
- P12. Überschriftenebenen sind deutlich unterscheidbar (Abschnitt groß mit Linie darüber,
  Unterabschnitt mit Randstrich, Unter-Unterabschnitt als kleine Versalzeile, Inhalt eingerückt).
  Ebenen zählen relativ zur flachsten Überschrift der Seite, damit Notion-Seiten, die bei `##`
  beginnen, richtig gegliedert sind. Eine leere Oberüberschrift erscheint, sobald darunter etwas steht.
- P13. Gliederung bearbeiten: „+“ neben jeder Überschrift fügt darunter einen Abschnitt gleicher
  Ebene ein. Beim Ändern der Ebene wandern die Unterabschnitte mit (abschaltbar). Weicht die
  Gliederung von der Vorlage ab, bietet „Ebenen wie in der Vorlage“ an, sie anzugleichen; nur
  Ebenen ändern sich, die vorige Fassung bleibt im Verlauf. Fehlende Vorlagenüberschriften werden
  nach Titel erkannt und an ihrem Platz eingefügt.
- P14. Vorlagen-Editor: Zeilen per Griff ziehen (oder mit den Pfeiltasten am Griff verschieben),
  „+“ fügt direkt darunter ein, Entfernen steht abgesetzt ganz rechts. Die Vorlage Pflanze hat unter
  „Nachbarschaft“ jetzt „Gute Nachbarn“ und „Schlechte Nachbarn“; vorhandene Vorlagen bekommen sie
  einmalig nachgetragen, wenn sie fehlen.

Beim ersten Herumgehen mit den Seiten (1. Januar 2027, nachmittags):

- P15. Bilder im Vollbild: Antippen öffnet jedes Foto (im Text, Fotoleiste, Titelbild, Fotoreihe,
  Lageplan, Editor) im Original, nicht als Vorschau. Zwei Finger oder Mausrad zoomen, Doppeltipp
  zoomt auf die Stelle, Ziehen verschiebt; Wischen oder Pfeiltasten blättern durch die Bilder der
  Seite. Schließen mit ✕, Escape, der Zurück-Taste oder einem Tipp neben das Bild. Aus der Fotoreihe
  eines Ortes führt „Beobachtung öffnen“ weiter.
- P16. Orte nach Bereich: **Eigener Garten** und **Auswärts** (Drinnen bleibt eigene Gruppe).
  Unterorte erben den Bereich. Orte ohne Bereich stehen oben auf der Startseite mit „Garten“ und
  „Auswärts“ zum Antippen und „Alle zum eigenen Garten“. Die App ordnet nie selbst zu; neue Orte
  übernehmen den zuletzt gewählten Bereich als Vorschlag. Abgeleitete Tags `eigener-garten`, `auswaerts`.
- P17. Lageplan: eine Zeichnung oder ein Foto mit nummerierten Töpfen, in voller Auflösung (erst über
  4096 px verkleinert). Er hängt an einem Ort (angeboten: ein neuer Ort „Eigener Garten“), verlinkt
  aber keine Töpfe, weil die umziehen. Ein neuer Plan ersetzt den alten; frühere bleiben mit Datum.
  Der aktuelle steht oben in der Gruppe „Eigener Garten“, und jeder Ort im Garten hat „Lageplan“,
  um zu sehen, an welchem Topf man steht. Pläne stehen nicht in Fotoreihe und Fotoleiste und werden
  nie von selbst Titelbild.

Nach dem ersten eigenen Lageplan (1. Januar 2027, abends):

- P18. Lageplan direkt auf der Startseite ersetzen („Neuer Plan“) und entfernen (mit Nachfrage);
  danach gilt der vorige. Auch SVG wird angenommen und bleibt beim Zoomen scharf. Das Bild wird beim
  Einsetzen ganz eingelesen; klappt etwas nicht, erscheint eine Meldung statt eines stillen Abbruchs,
  und dieselbe Datei lässt sich gleich noch einmal wählen. Stand eines Plans ist, wann er eingesetzt wurde.
- P19. Die Gruppen der Orte (Noch ohne Bereich, Eigener Garten, Drinnen, Auswärts) lassen sich ein-
  und ausklappen; die App merkt sich das.
- P20. Mehrere Orte auf einmal anlegen: ein Name pro Zeile, alle mit derselben Lage, „Liegt in“ und
  demselben Bereich; vorhandene Namen werden übersprungen.
- P21. Vorlage Pilz mit Auswahlliste **Gehölze** (Ahorn bis Weide, erweiterbar), um zu sehen, welche
  Pilze an den Gehölzen eines Waldes vorkommen könnten. Vorhandene Pilz-Vorlagen bekommen sie einmal
  nachgetragen, ohne neueren Zeitstempel, damit sie beim Zusammenführen keine eigenen Änderungen an der
  Vorlage überstimmt. Im Filter genügt bei mehreren Werten derselben Liste einer (gehölze:buche oder
  gehölze:eiche), alles andere gilt weiter zusammen. Beim Bearbeiten sind Werte, die schon im Text
  stehen (Buchenholz, Kiefernwälder), gestrichelt markiert; übernommen wird nur per Tipp. Pflegen kennt
  „Pilz ohne Gehölze“.
- P22. Arten am Ort bearbeiten: „Arten bearbeiten“ zeigt alle Arten des Ortes zum An- und Abhaken.
  Abhaken trägt „nicht mehr da“ ein, Anhaken (auch neue Arten) „da“; beides als Eintrag mit Zeitpunkt,
  frühere Beobachtungen bleiben. Der jüngste Eintrag entscheidet, Verweise im Text zählen nur, solange
  nichts anderes eingetragen ist. Optional „Bestand aufgenommen“: alle angehakten jetzt gesehen. Der Ort
  zeigt die aktuellen Arten und darunter „Früher hier“.
- P23. Listenwerte, zu denen es eine Seite in Gelesen gibt (Titel oder deutscher Name, genau gleich),
  führen zu ihr; die Seite zeigt umgekehrt, wo sie eingetragen ist („In „Gehölze“ bei …“). Aus „Buche“
  wird so ein Verweis, sobald eine Seite „Buche“ unter ihren Namen hat (z. B. „Rotbuche, Buche“).
- P24. Rückgängig: Jede Änderung an einer Seite lässt sich in derselben Sitzung zurücknehmen, auch
  mehrere Schritte nacheinander („Zuletzt: Abschnitt „…“ entfernt · ↶ Rückgängig“ oben auf der Seite).
  Nach dem Entfernen eines Abschnitts, einer Seite oder eines Eintrags bietet die Meldung „Rückgängig“
  an; gelöschte Seiten und Einträge kommen samt Fotos zurück. Rückgängig ist selbst eine Änderung
  (neue Fassung), damit das Zusammenführen stimmt; hat sich die Seite inzwischen anders geändert (etwa
  durch ein geladenes Archiv), wird nichts überschrieben. Für später: Im Verlauf lassen sich einzelne
  Abschnitte einer älteren Fassung zurückholen, ohne den Rest der Seite anzutasten.

Verteilen statt einer zu mächtigen Startseite (1. Januar 2027, später Abend):

- P25. Reiter unten in Daumenreichweite: Start · Orte · Karte · Gelesen · Logbuch, mit Symbolen.
  Der Reiter Jahr entfällt; sein Inhalt steckt in „Möglichkeiten im Monat“ (Monat blättern, „Früher
  im Monat beobachtet“ nach Jahren, „Tätigkeiten zuordnen“). Archiv bleibt oben rechts.
- P26. Start: Möglichkeiten im Monat, laufende Projekte, die letzten drei Beobachtungen („Alle im
  Logbuch“), Statistik zum Aufklappen (Beobachtungen, Arten, Seiten, Orte, Projekte, Fotos;
  Beobachtungen je Monat der letzten zwölf Monate; häufigste Arten).
- P27. Orte und Logbuch als eigene Reiter; die Suche mit Filter gilt dort, auf Start und der Karte.
- P28. Gelesen im Stil der früheren Startseite: nach Gruppen und Familien, Gruppen einklappbar;
  mit Suche oder Filter die Trefferliste. Lücken unter „Pflegen“ (eingeklappt). Tags, auch aus
  Auswahllisten (gehölze:buche), über die Vorschläge der Suche.
- P29. Keine Tag-Wolke mehr unter der Suche: Vorschläge beim Tippen und eine Aufklappliste „Tags ▾“
  (selbst vergebene, dann abgeleitete, nach Häufigkeit); aktive Filter als kleine Chips.
- P30. Rundgang am Ort ohne eigenen Modus: oben auf der Ortsseite „Art markieren“, „Arten
  abhaken“, „Foto / Video“ (öffnet gleich die Beobachtung am Ort mit dem Bild) und „Notiz“. Videos
  über 50 MB erst nach Rückfrage.
- P31. Vorlage Pilz mit „Geruch“ unter Aussehen (nach „Fleisch“); vorhandene Vorlagen einmal ergänzt.
- Später: Die Karte zeigt die Möglichkeiten des gewählten Monats (dafür fehlen noch Daten).

## Vorschlag für neue Vorlagen

**Vogel:** Aussehen (Männchen, Weibchen, Jungvogel) · Stimme und Rufe · Lebensraum · Nahrung ·
Brut und Nest · Jahresverlauf (Standvogel, Zugvogel) · Verhalten · Rolle im Ökosystem ·
Mögliche Verwechslungen · Quellen

**Tier:** Aussehen · Spuren und Zeichen · Lebensraum · Nahrung · Fortpflanzung · Aktivität
(Tageszeit, Jahreszeit) · Rolle im Ökosystem · Mögliche Verwechslungen · Quellen

**Insekt** (aus Ocypus olens erweitert): Aussehen · Lebensweise (Ei, Larve, Puppe, Imago;
je Ernährung und Lebensraum) · Rolle im Ökosystem · Beziehungen zu anderen Arten ·
Begegnungen bei uns · Mögliche Verwechslungen · Quellen

**Fisch:** Aussehen · Lebensraum · Nahrung · Laichzeit · Schonzeit und Mindestmaß (laut Quelle,
mit Stand) · Mögliche Verwechslungen · Quellen

**Pflanze** und **Pilz**: wie eure Notion-Vorlagen.

**Ort:** Beschreibung · Abmessungen · Substrat · Bepflanzung oder Bewohner · Pflege
(Gießen, Düngen, Schnitt) · Berichte

**Thema:** frei, ohne feste Überschriften

## Stufenplan

1. **Seiten, Vorlagen, erweiterte Beobachtung, Art markieren, Jahresliste, Zusammenführen mit
   Abschnittsvergleich** (A, B0, B, C1–C5, E1–E4, G) – *umgesetzt am 31. Dezember 2026*,
   dazu eigene Beobachtungen auf der Seite der Art (Wunsch vom selben Tag)
2. **Startseite, Karte mit Tag-Kombinationen und abgeleiteten Tags, Tag-Vorschläge, Monatsmodus
   auf der Karte** (I, J, K, C6) – *umgesetzt am 31. Dezember 2026*; die Zuordnung der
   Tätigkeiten (I4) steht im Reiter Jahr unter „Tätigkeiten zuordnen“
3. **Bekannte Orte mit Zeitleiste und Kartenebene** (D1–D9, E5) – *umgesetzt am 31. Dezember 2026*
4. **Notion-Import** (F) – vorgezogen, weil die Töpfe als Orte schon da sind und die Notion-Projekte
   veraltet sind; mit Anhangtyp „Datei“ – *umgesetzt am 31. Dezember 2026*
5. **Projekte mit Checklisten** (H) – *umgesetzt am 1. Januar 2027*, zusammen mit Auswahllisten,
   Fotos im Text und Inhaltsverzeichnis (P7–P10)
6. **Gliederung** (P11–P14), **Garten und Bilder** (P15–P20) und **Gehölze bei Pilzen** (P21–P23) und **Rückgängig** (P24) – *umgesetzt am 1. Januar 2027*
7. **Verteilte Oberfläche** (P25–P31) – *umgesetzt am 1. Januar 2027*

## Entscheidungen

- Seiten werden abschnittsweise bearbeitet.
- „Archiv“ wandert in ein Menü oben rechts; Reiter: Start, Karte, Gelesen, Jahr.

- Der Reiter heißt **Gelesen**: ehrlich gegenüber dem, was selbst beobachtet und gedeutet ist.
  Arten sind Seiten in Gelesen; es gibt keinen eigenen Bereich „Arten“.
- Die Startseite ersetzt den Reiter „Einträge“; über sie sind alle Einträge erreichbar
  (25 auf einmal, dann „Weitere zeigen“).
- Abgeleitete Tags werden nie gespeichert und sind in der Auswahl gestrichelt umrandet.
- Bekannte Orte sind eigene Dokumentation und stehen nicht in Gelesen. Technisch sind sie Seiten
  mit `typ: "ort"`, damit Fassungen, Verlauf und Zusammenführen gleich funktionieren.
- Beobachtungen verweisen mit `ort_seite` auf einen Ort; die gemessenen Koordinaten (`ort`)
  bleiben davon unberührt.
- Die App schlägt Orte in der Nähe (bis 100 m) vor, ordnet aber nie selbst zu.
- Der Notion-Export bleibt auf dem Gerät; der Import ist eine Funktion der App.
- Import-Vorschläge: Gruppe aus den Überschriften der Übersichtsseite (Wort für Wort, damit
  „Pflanzenanbau“ keine Pflanze macht); sonst Topf-Titel oder „Bepflanzung“ → Ort, reine Fotoreihe
  unter datierten Überschriften → Ort, „Gattung art“ → Art; Datenbanken mit Status oder Fälligkeit
  und andere Exporte → „Aus Notion“ ohne Haken; Vorlagen und „Unbenannt“ ohne Haken.
- Lernmodus, standardmäßig an: Fachnamen sind Titel und überall sichtbar; deutsche Namen erscheinen
  in Listen nicht und auf der Seite erst nach Antippen. Gespeichert, gesucht und exportiert werden sie
  weiterhin. Hervorhebungen, die Notion als HTML schreibt (`<u>`, `<b>`, `<br>` …), werden dargestellt.
- Fotos aus Notion bekommen ein geschätztes Datum (Überschrift darüber oder Anlegedatum) und
  zeigen es als „ca. Juli 2024“.
- Eigene Beobachtungen einer Art erscheinen auf ihrer Seite, sichtbar getrennt vom Gelesenen.
