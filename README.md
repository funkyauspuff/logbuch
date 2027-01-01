# Logbuch

Private Naturbeobachtungen, offline, ohne Server und ohne Konto.

Du schreibst auf, was du wahrnimmst. Das Logbuch hält Zeit und Standort fest,
nimmt Fotos und Ton auf und zeigt alle Orte auf einer Karte, filterbar nach Tags
(zum Beispiel `#essbar`). **Beobachtung** und **Deutung** sind getrennte Felder:
erst das Wahrgenommene, die Interpretation darf später kommen.

Dazu kommt **Gelesen**: Seiten über Pflanzen, Pilze, Insekten, Vögel, Tiere, Fische,
Boden und Zusammenhänge. Was dort steht, ist Gelesenes aus Quellen, mit Datum der
letzten Prüfung, kein gesichertes Wissen. So bleibt sichtbar, was selbst beobachtet,
was selbst gedeutet und was von außen übernommen ist.

## Eigenschaften

- **Privat**: Alle Daten bleiben im Browser-Speicher (IndexedDB) des Geräts. Es gibt keinen Server.
- **Offline**: Nach dem ersten Öffnen funktioniert alles ohne Netz (Service Worker).
  Kartenkacheln einer Gegend, die du einmal mit Netz angesehen hast, bleiben gespeichert.
  Ohne Kacheln zeigt die Karte ein Gradnetz mit Maßstab.
- **Archiv**: Export als gewöhnliche ZIP-Datei mit `logbuch.json`, `eintraege.md`,
  `LIESMICH.md` und den Mediendateien. Lesbar ohne die App, von Menschen und KI-Systemen.
  Siehe [ARCHIVFORMAT.md](ARCHIVFORMAT.md).
- **Zusammenführen**: Archive mehrerer Geräte oder Personen lassen sich laden.
  Einträge werden über ihre UUID erkannt; die neuere Fassung gewinnt; Löschungen übertragen sich.
- **Fünf Reiter unten**, in Daumenreichweite: Start, Orte, Karte, Gelesen, Logbuch; das Archiv
  oben rechts.
- **Start**: Möglichkeiten des Monats (Säen, Ernten, Beobachten; Monat blätterbar, dazu was früher
  in diesem Monat beobachtet wurde, und welche Tätigkeit wohin gehört), laufende Projekte, die
  letzten drei Beobachtungen und eine aufklappbare Statistik. Das Gerät merkt sich, was offen ist.
- **Logbuch**: alle Beobachtungen mit Suche, seitenweise, keine geht verloren; dazu die frühere
  Notion-Sammlung.
- **Tags mit Vorschlägen**: Beim Tippen in Suche und Tag-Feldern erscheinen vorhandene Tags; alle
  Tags stehen außerdem in der Aufklappliste „Tags ▾“ neben der Suche.
  Abgeleitete Tags (`beobachtung`, `markierung`, die Gruppe und die Tags einer verknüpften Art)
  bildet die App beim Filtern selbst; so findet „pilz + essbar“ auch Beobachtungen ohne eigene Tags.
- **Karte zur Orientierung**: Filter mit Tag-Kombinationen, Monatsmodus („Ernten im Oktober“),
  Beobachtungen und Markierungen in unterschiedlichen Farben mit Legende.
- **Bekannte Orte**: ein Topf, ein Beet, ein Totholzstamm, drinnen oder draußen, auch ineinander
  (Topf auf der Terrasse). Beobachtungen lassen sich einem Ort zuordnen; die App schlägt Orte in
  der Nähe vor. Jeder Ort hat eine Zeitleiste nach Jahreszeit (Durchgänge wie „2025 Sommer“ und
  Beobachtungen), eine Fotoreihe zum Vergleichen und eine eigene Ebene auf der Karte. Orte sind
  eigene Dokumentation und stehen deshalb nicht in Gelesen.
- **Eigener Garten und auswärts**: Orte gehören zum eigenen Garten oder liegen auswärts; Unterorte
  erben das. Für den Garten lässt sich ein **Lageplan** einsetzen, etwa eine Zeichnung mit
  nummerierten Töpfen (auch als SVG). Er steht oben in der Gartengruppe und lässt sich dort ersetzen
  oder entfernen, jeder Topf führt zu ihm, und frühere Pläne bleiben mit Datum erhalten. Die Gruppen
  lassen sich einklappen, und mehrere Orte lassen sich auf einmal anlegen.
- **Rückgängig**: Änderungen an Seiten lassen sich zurücknehmen, auch mehrere Schritte; nach dem
  Entfernen eines Abschnitts, einer Seite oder eines Eintrags steht „Rückgängig“ gleich in der Meldung.
  Im Verlauf lassen sich einzelne Abschnitte einer älteren Fassung zurückholen.
- **Arten am Ort**: „Arten bearbeiten“ hält fest, was nicht mehr da ist oder neu dazukam, als Eintrag
  mit Zeitpunkt; der Ort zeigt den aktuellen Stand und darunter „Früher hier“. Mit „Bestand aufgenommen“
  wird eine vollständige Bestandsaufnahme daraus.
- **Vollbild**: Jedes Foto öffnet sich beim Antippen im Original. Mit zwei Fingern, Doppeltipp
  oder Mausrad lässt es sich vergrößern, um auch kleine Zahlen zu lesen.
- **Aus Notion übernehmen**: Ein Notion-Export („Markdown & CSV“ als ZIP) wird im Browser gelesen;
  vor dem Übernehmen zeigt die App alle Seiten mit Vorschlag (Art und Gruppe, bekannter Ort, Thema,
  „Aus Notion“) zum Abhaken. Töpfe werden Orte mit Zeitleiste, Monatslisten werden Tätigkeiten,
  Links werden Verweise, Fotos und PDFs kommen mit. Ein zweiter Import doppelt nichts.
- **Projekte**: Vorhaben mit Status, Zeitraum, verknüpften Orten und Seiten, Aufgaben zum Abhaken
  (`- [ ] Erde holen` im Text) und zugeordneten Beobachtungen, nach Monat. Auf der Karte über ihren
  Tag; abgeschlossene Projekte sind auf der Startseite eingeklappt.
- **Auswahllisten**: eigene Listen mit Werten zum Antippen, z. B. „Standort: Sonne, Halbschatten“,
  in Vorlagen festlegbar und auf jeder Seite erweiterbar; gefiltert wird mit `standort:halbschatten`.
  Textfelder mit Komma-Werten (etwa „Indikator“ aus Notion) lassen sich in Listen umwandeln.
  Mehrere Werte derselben Liste im Filter bedeuten „einer davon“: `gehölze:buche` und
  `gehölze:eiche` zeigen die Pilze an Buche oder Eiche. Die Vorlage Pilz bringt die Liste „Gehölze“ mit.
  Gibt es zu einem Wert eine Seite in Gelesen (Titel oder deutscher Name), führt er dorthin, und die
  Seite zeigt, wo sie eingetragen ist.
- **Fotos im Text und Inhaltsverzeichnis**: Fotos lassen sich an jeder Stelle eines Abschnitts
  einfügen; jede Seite mit Abschnitten zeigt oben ein Inhaltsverzeichnis, und beim Hochscrollen
  erscheint „↑ Inhalt“.
- **Gliederung**: drei gut unterscheidbare Überschriftenebenen; „+“ fügt neben einer Überschrift
  einen Abschnitt ein, Unterabschnitte wandern beim Ändern der Ebene mit, und „Ebenen wie in der
  Vorlage“ gleicht importierte Seiten an ihre Vorlage an. Im Vorlagen-Editor lassen sich Zeilen
  ziehen und an beliebiger Stelle einfügen.
- **Pflegen**: Der Reiter Gelesen zeigt die Seiten nach Gruppen und Familien (einklappbar) und unter
  „Pflegen“ Lückenlisten (ohne Familie, ohne Ernte, ohne Foto, ohne Quelle, nie geprüft, Pilz ohne
  Gehölze); antippen öffnet die Seite gleich an der passenden Stelle. Seiten zeigen oben ein Titelbild (wählbar), Abschnitte
  lassen sich beim Bearbeiten verschieben, und Orte bekommen ihre Koordinaten direkt auf ihrer Seite.
- **Lernmodus** (standardmäßig an): Arten erscheinen mit ihrem Fachnamen; der deutsche Name zeigt
  sich auf der Seite erst nach Antippen, damit sich die Fachnamen einprägen. Die Suche findet Arten
  weiterhin auch unter ihrem deutschen Namen.
- **Dateien an Seiten**: PDFs, Tabellen und andere Dateien lassen sich an Seiten hängen und reisen
  im Archiv mit.
- **Gelesen**: Seiten aus anpassbaren Vorlagen je Gruppe, abschnittsweise bearbeitbar,
  mit Tags, Feldern, Tätigkeiten im Jahr (z. B. Aussaat März–April), Fotos, Verlauf und
  eigenen Beobachtungen der Art direkt auf der Seite.
- **Art markieren**: bekannte Art wählen, Ort, Zeit und Wetter kommen automatisch. Neue Arten
  lassen sich direkt aus der Suche anlegen.
- **Am Ort erfassen**: Oben auf jeder Ortsseite stehen „Art markieren“, „Arten abhaken“,
  „Foto / Video“ und „Notiz“ für den Rundgang. Videos über 50 MB kommen erst nach Rückfrage dazu.
- **Zusammenführen mit Vergleich**: Wurde dieselbe Seite auf zwei Geräten geändert, zeigt die
  App beide Fassungen Abschnitt für Abschnitt und man wählt A, B oder beide.
- **Auszüge**: Ausgewählte Einträge lassen sich ohne Ort, Namen und Wetter weitergeben, auf Wunsch mit den verknüpften Seiten aus Gelesen; Fotos und Ton werden dabei von Metadaten befreit. Bekannte Orte gehen nie mit.
- **Sparsam**: Fotos werden standardmäßig auf 2048 px verkleinert (abschaltbar).
- **Keine Abhängigkeiten**: eine HTML-Datei mit eigenem JavaScript. Karte und ZIP sind selbst geschrieben.

## Aufbau

```
index.html              die ganze App: HTML, CSS und JavaScript in einer Datei,
                        kommentiert und in nummerierte Abschnitte gegliedert
ARCHIVFORMAT.md         Formatbeschreibung des Archivs (liegt jedem Archiv als LIESMICH.md bei)
sw.js                   Service Worker für den Offline-Betrieb
manifest.webmanifest    App-Beschreibung für „Zum Startbildschirm hinzufügen“
icon.svg, icon-*.png    Symbole
LICENSE                 MIT-Lizenz
ANFORDERUNGEN.md        was das Logbuch können soll, mit Stufenplan
tests/                  automatische Tests (pytest + Playwright)
```

## Installieren

Die App läuft unter https://funkyauspuff.github.io/logbuch/

1. Die Adresse auf dem Handy einmal mit Internet öffnen.
2. „Zum Startbildschirm hinzufügen“ bzw. „App installieren“ wählen.
3. Fertig. Danach startet das Logbuch wie eine App und braucht kein Netz mehr.

Jedes Gerät hat seinen eigenen Speicher. Daten wandern nur über Archive zwischen Geräten.

**Wichtig:** Der Browser kann Website-Daten löschen, etwa beim „Browserdaten löschen“
oder wenn das Gerät sehr voll ist. Unter *Archiv* lässt sich der Speicher als
dauerhaft markieren. Trotzdem: regelmäßig ein Archiv sichern.

Geräte ohne GPS (viele Tablets) finden ihren Standort nur mit WLAN. Ohne Netz lässt
sich der Ort dort von Hand eintragen oder auf der Karte wählen.

Eine eigene Kopie: Repository forken, unter *Settings → Pages* „Deploy from a branch“,
`main` und `/ (root)` wählen.

## Ändern

Die App ist bewusst eine einzige Datei (`index.html`) ohne Build-Schritt und ohne
Abhängigkeiten. Die Abschnitte des Skripts sind an seinem Anfang aufgelistet.

- Nach jeder Änderung in `sw.js` die `VERSION` erhöhen, damit installierte Geräte
  die neue Fassung laden.
- Die Formatbeschreibung steht zweimal: als `ARCHIVFORMAT.md` und eingebettet in
  `index.html` (im `<script type="text/markdown" id="archivformat">`). Beide gleich halten.
- Wird das Archivformat erweitert: neue Felder optional halten, unbekannte Felder
  beim Lesen erhalten, `version` nur bei inkompatiblen Änderungen erhöhen.

## Testen

```
pip install pytest playwright
playwright install chromium
pytest tests/
```

Die Tests starten die App in einem eigenen Browser, legen Beobachtungen und Seiten an,
markieren Arten, speichern und laden Archive zwischen zwei „Geräten“ und prüfen das
Zusammenführen. Sie laufen offline; Wetter, Karte und Schriften werden abgefangen.
Nach jeder Änderung an `index.html` laufen lassen.

## Entstehung

Das Logbuch ist im Gespräch mit Claude (Anthropic) entstanden. Idee, Anforderungen
und der Grundsatz, Beobachtung und Deutung zu trennen, stammen von uns; der Code
wurde von Claude geschrieben und von uns auf Handy und Tablet getestet.
