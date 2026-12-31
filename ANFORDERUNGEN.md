# Logbuch – Anforderungen für die Wissensbasis

Stand: 31. Dezember 2026, dritte Fassung (nach dem ersten Ausprobieren von Stufe 1). Grundlage: Gespräch und Notion-Exporte (Calendula officinalis,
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

### D. Bekannte Orte (Stufe 2)
- D1. Ein bekannter Ort hat Namen, optional Koordinaten, Beschreibung, Felder (z. B. Abmessungen,
  Substrat), Fotos und verknüpfte Arten („Bepflanzung“, „Bewohner“).
- D2. Beobachtungen lassen sich einem bekannten Ort zuordnen; beim Eintragen schlägt die App
  bekannte Orte in der Nähe vor.
- D3. Die Seite eines Ortes zeigt alle Beobachtungen als Zeitleiste, nach Jahr und Jahreszeit
  gruppiert, damit man z. B. verschiedene Sommer vergleichen kann.
- D4. Bekannte Orte sind auf der Karte als eigene, filterbare Ebene sichtbar.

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

### H. Projekte
- H1. Ein Projekt hat Titel, Text (abschnittsweise bearbeitbar), Tags und verknüpfte Orte, Arten
  und Seiten.
- H2. Beobachtungen von verschiedenen Orten lassen sich einem Projekt zuordnen; das Projekt zeigt
  sie als Zeitleiste und auf einer Karte.
- H3. Die Projektliste ist durchsuchbar; abgeschlossene Projekte lassen sich ausblenden.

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

### F. Notion-Import (Stufe 3)
- F1. Import eines Notion-Exports „Markdown & CSV“ als ZIP.
- F2. Eigenschaften am Seitenanfang (`Tags:`, `Aussaat:`, `Ernte:`, `Indikator:`, `URL:` …) werden
  zu Tags, Tätigkeiten und freien Feldern. Monatsnamen werden erkannt, egal in welcher Reihenfolge.
- F3. Notion-Links (`app.notion.com/p/…-<id>`) werden zu Links zwischen Seiten.
- F4. Bilder aus dem Export werden übernommen.
- F5. Seiten über Töpfe werden zu bekannten Orten; ihr Text (Durchgänge, Zwischenberichte) bleibt
  vollständig als Text erhalten.
- F6. Ein erneuter Import erkennt bereits importierte Seiten an der Notion-id und doppelt nichts.

### G. Qualität
- G1. Jede Stufe kommt mit automatischen Tests (Python, pytest + Playwright), die ihr selbst
  laufen lassen könnt: `pytest tests/`.
- G2. Bestehende Funktionen (Beobachtungen, Karte, Archiv, Auszug) werden bei jeder Stufe mitgetestet.
- G3. Weiterhin eine Datei, keine Abhängigkeiten, offline nutzbar.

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
3. **Bekannte Orte mit Zeitleiste und Kartenebene** (D, E5)
4. **Projekte** (H)
5. **Notion-Import** (F)

## Entscheidungen

- Seiten werden abschnittsweise bearbeitet.
- „Archiv“ wandert in ein Menü oben rechts; Reiter: Start, Karte, Gelesen, Jahr.

- Der Reiter heißt **Gelesen**: ehrlich gegenüber dem, was selbst beobachtet und gedeutet ist.
  Arten sind Seiten in Gelesen; es gibt keinen eigenen Bereich „Arten“.
- Die Startseite ersetzt den Reiter „Einträge“; über sie sind alle Einträge erreichbar
  (25 auf einmal, dann „Weitere zeigen“).
- Abgeleitete Tags werden nie gespeichert und sind in der Auswahl gestrichelt umrandet.
- Eigene Beobachtungen einer Art erscheinen auf ihrer Seite, sichtbar getrennt vom Gelesenen.
