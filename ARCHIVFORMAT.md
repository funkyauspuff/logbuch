# Logbuch-Archiv, Format Version 1

Dieses Archiv enthält Naturbeobachtungen aus der App „Logbuch“. Es ist so gebaut,
dass Menschen und Programme (auch KI-Systeme) es ohne die App lesen können.
Alles darin sind offene, gewöhnliche Dateien: ZIP, JSON, Markdown, JPEG, WebM/MP4.

## Inhalt der ZIP-Datei

| Pfad | Inhalt |
|---|---|
| `LIESMICH.md` | diese Beschreibung |
| `logbuch.json` | alle Einträge, maschinenlesbar. Diese Datei ist maßgeblich. |
| `eintraege.md` | dieselben Einträge als lesbarer Text, chronologisch. Nur zum Lesen; beim Import wird sie ignoriert. |
| `seiten/<gruppe>/<titel>.md` | jede Seite aus „Gelesen“ als lesbare Markdown-Datei (ähnlich einem Notion-Export). Nur zum Lesen. |
| `orte/<titel>.md` | jeder bekannte Ort als lesbare Markdown-Datei. Nur zum Lesen. |
| `projekte/<titel>.md` | jedes Projekt als lesbare Markdown-Datei. Nur zum Lesen. |
| `aus-notion/<titel>.md` | Seiten, die aus einer früheren Notion-Sammlung übernommen wurden (Projekte, Aufgaben, Tagebuch). Nur zum Lesen. |
| `medien/<eintrag-id>/<medien-id>.<endung>` | Fotos, Tonaufnahmen und Videos als normale Dateien |

## Grundsatz: Beobachtung und Deutung getrennt

Jeder Eintrag trennt **Beobachtung** (was wahrgenommen wurde: gesehen, gehört,
gerochen, gefühlt) von **Deutung** (Bestimmung, Vermutung, Erklärung).
Wer das Archiv auswertet, sollte diese Trennung respektieren:
`beobachtung` ist Rohmaterial, `deutung` ist eine vorläufige oder spätere
Interpretation und kann falsch sein. Eine Auswertung sollte neue Deutungen
als eigene Vorschläge kennzeichnen und die vorhandenen Texte nicht umschreiben.

## Gelesen: Seiten über Lebewesen und Themen

Neben den Beobachtungen enthält das Archiv Seiten aus „Gelesen“. **Gelesen ist kein
gesichertes Wissen**, sondern das, was die Schreibenden aus Quellen gelesen haben, mit
Datum der letzten Prüfung. Es kann unvollständig sein und sich ändern; eine heute als
essbar beschriebene Art kann morgen anders bewertet werden. Wer das Archiv auswertet,
sollte drei Dinge auseinanderhalten:

1. **Beobachtung** (`eintraege[].beobachtung`): selbst wahrgenommen.
2. **Deutung** (`eintraege[].deutung`): eigene Interpretation.
3. **Gelesenes** (`seiten[]` mit `typ` `art` oder `thema`): aus Quellen übernommen, mit `geprueft` als Stand.

**Bekannte Orte** (`seiten[]` mit `typ: "ort"`) sind dagegen eigene Dokumentation: ein Topf,
ein Beet, ein Totholzstamm, mit Notizen zu Bepflanzung, Substrat und Pflege. Sie stehen im selben
Abschnitt `seiten`, damit Fassungen und Zusammenführen gleich funktionieren, gehören aber nicht
zum Gelesenen.

**Projekte** (`seiten[]` mit `typ: "projekt"`, `gruppe: "Projekt"`) sind eigene Planung und
Dokumentation: ein Vorhaben mit Status, Zeitraum, verknüpften Orten und Seiten, Aufgaben im Text
und zugeordneten Beobachtungen (`eintraege[].projekte`).

**Aus Notion** (`seiten[]` mit `typ: "notiz"`, `gruppe: "Aus Notion"`) sind unverändert übernommene
Seiten einer früheren Notion-Sammlung, etwa alte Projekte und Aufgaben: weder Gelesenes noch
Beobachtung. Ihre Notion-Eigenschaften stehen in `felder`.

## logbuch.json

```json
{
  "format": "logbuch-archiv",
  "version": 1,
  "exportiert": "2026-10-17T19:54:00+02:00",
  "exportiert_von": "Mira",
  "anzahl_eintraege": 1,
  "anzahl_seiten": 1,
  "eintraege": [
    {
      "id": "3f0c2a8e-5b1d-4c7e-9a10-2b6f1d0e7c55",
      "erstellt": "2026-10-17T16:44:10+02:00",
      "geaendert": "2026-10-17T16:51:02+02:00",
      "zeitpunkt": "2026-10-17T16:44:00+02:00",
      "zeitzone": "Europe/Berlin",
      "autor": "Mira",
      "bearbeitet_von": "Mira",
      "ort": {
        "lat": 52.516275, "lon": 13.377704,
        "genauigkeit_m": 12, "hoehe_m": 118,
        "quelle": "gps", "name": "Hinterhof"
      },
      "beobachtung": "Drei Ameisenstraßen am Fuß der Mauer, eine führt in die Ritze unter dem Fallrohr.",
      "deutung": "Vermutlich Lasius niger.",
      "tags": ["ameisen", "hof"],
      "wetter": { "text": "bedeckt, windstill", "temperatur_c": 11, "quelle": "selbst" },
      "medien": [
        { "id": "a91e…", "typ": "foto", "mime": "image/jpeg", "bytes": 482113,
          "datei": "medien/3f0c2a8e-…/a91e….jpg" }
      ]
    }
  ]
}
```

### Auszüge

Ein Archiv kann ein **Auszug** sein: ausgewählte Einträge, bei denen beim Export
bewusst Angaben entfernt wurden. Dann steht oben in `logbuch.json` zusätzlich:

```json
"auszug": { "weggelassen": ["ort", "autor", "wetter"], "hinweis": "…" }
```

Mögliche Werte in `weggelassen`: `ort` (dann ist `ort` überall `null` und `zeitzone` fehlt),
`autor` (dann fehlen `autor`, `bearbeitet_von` und `exportiert_von`), `wetter` (dann ist
`wetter` `null`; auch `ort_seite` fehlt), `fotos`, `ton`, `videos`. Ein Auszug kann die mit
den Einträgen verknüpften Seiten aus Gelesen enthalten (ohne `verlauf` und `konflikt`, ohne
Namen, wenn `autor` weggelassen ist); bekannte Orte enthält er nie. Fehlende Angaben in einem Auszug bedeuten also
„absichtlich nicht weitergegeben“, nicht „unbekannt“. Fotos in Auszügen sind neu
kodierte JPEGs ohne Metadaten; Ton ist WAV (mono, 32 kHz, 16 bit) ohne Metadaten.
Videos werden nicht neu kodiert; in MP4/MOV/3GP werden Ortsangaben (`©xyz`, `loci`,
ISO-6709-Koordinaten) unkenntlich gemacht, WebM bleibt unverändert.

### Felder eines Eintrags

| Feld | Bedeutung |
|---|---|
| `id` | UUID. Bleibt über alle Geräte und Archive gleich. Schlüssel beim Zusammenführen. |
| `erstellt`, `geaendert` | ISO 8601 mit Zeitzonen-Versatz. `geaendert` entscheidet beim Zusammenführen. |
| `zeitpunkt` | Wann die Beobachtung stattfand (kann vom Anlegen abweichen). ISO 8601 mit Versatz. |
| `zeitzone` | IANA-Name der Zeitzone des Geräts, z. B. `Europe/Berlin`. |
| `autor` | Wer den Eintrag angelegt hat (frei gewählter Name auf dem Gerät). |
| `bearbeitet_von` | Wer zuletzt geändert hat. |
| `ort` | `null` oder ein Objekt: `lat`, `lon` in Dezimalgrad WGS 84 (wie GPS und OpenStreetMap); `genauigkeit_m` = vom Gerät gemeldeter Radius der Unsicherheit in Metern; `hoehe_m` = Höhe über dem Ellipsoid, falls gemeldet, sonst `null`; `quelle` = `"gps"` (vom Gerät gemessen), `"hand"` (eingetippt oder korrigiert) oder `"karte"` (nachträglich auf der Karte gewählt, z. B. ein bekannter Ort aus der Erinnerung; `genauigkeit_m` ist dann aus dem Kartenmaßstab geschätzt); `name` = freier Ortsname. |
| `beobachtung` | Freitext. Das Wahrgenommene. |
| `deutung` | Freitext, darf leer sein. Interpretation. |
| `tags` | Liste von Schlagwörtern, klein geschrieben, ohne `#`, Leerzeichen als `-`. |
| `wetter` | `null` oder `text`, `temperatur_c`, `quelle`. `quelle` ist `"selbst"` (selbst wahrgenommen) oder `"open-meteo"` (Modellwert eines Wetterdienstes für den Ort, nicht vor Ort gemessen). |
| `medien` | Liste der angehängten Dateien: `id`, `typ` (`"foto"`, `"ton"`, `"video"` oder bei Seiten auch `"datei"`), `mime`, `bytes`, `datei` (Pfad im Archiv). |
| `arten` | Optional: ids von Seiten aus `seiten`, mit denen die Beobachtung verknüpft ist (z. B. die beobachtete Art). |
| `markierung` | Optional `true`: Der Eintrag ist eine schnelle Markierung einer Art („hier gesehen“), oft ohne Text. |
| `arten_namen` | Optional, nur zum Lesen: Namen der verknüpften Arten. Wird beim Import ignoriert. |
| `nicht_mehr` | Optional: ids von Arten, die an diesem bekannten Ort (`ort_seite`) nicht mehr da sind. Was eine Art „jetzt“ an einem Ort ist, ergibt der jüngste Eintrag: `arten` heißt da, `nicht_mehr` heißt weg; Verweise im Text des Ortes zählen nur, solange nichts anderes eingetragen ist. Beim Zusammenführen zweier Fassungen wie `arten` vereinigt. |
| `nicht_mehr_namen` | Optional, nur zum Lesen: Namen dazu. Wird beim Import ignoriert. |
| `bestand` | Optional `true`: Bestandsaufnahme – `arten` enthält alle Arten, die zu diesem Zeitpunkt am Ort gesehen wurden. Ohne `bestand` stehen in `arten` nur neu oder wieder gesehene. |
| `ort_seite` | Optional: id des bekannten Ortes (eine Seite mit `typ: "ort"`), an dem beobachtet wurde. Unabhängig von `ort`, das die gemessenen Koordinaten enthält. |
| `ort_seite_name` | Optional, nur zum Lesen: Name dieses Ortes. Wird beim Import ignoriert. |
| `projekte` | Optional: ids der Projekte (Seiten mit `typ: "projekt"`), denen die Beobachtung zugeordnet ist. |
| `projekte_namen` | Optional, nur zum Lesen: Namen dieser Projekte. Wird beim Import ignoriert. |
| `geloescht` | Nur vorhanden, wenn `true`: Der Eintrag wurde gelöscht. Er bleibt als „Grabstein“ mit `id`, `erstellt`, `geaendert` erhalten, damit sich das Löschen beim Zusammenführen auf andere Geräte überträgt. Grabsteine bei der Auswertung überspringen. |

Unbekannte zusätzliche Felder sollen beim Lesen ignoriert und beim Schreiben möglichst erhalten werden.

### Felder einer Seite (`seiten[]`)

| Feld | Bedeutung |
|---|---|
| `id` | UUID der Seite, über alle Geräte gleich. |
| `typ` | `"art"` (Lebewesen), `"thema"` (z. B. Boden, Zusammenhänge), `"ort"` (bekannter Ort, eigene Dokumentation; `gruppe` ist dann `Ort`), `"projekt"` (`gruppe` ist `Projekt`) oder `"notiz"` (aus Notion übernommen; `gruppe` ist `Aus Notion`). |
| `gruppe` | Gruppe, z. B. `Pflanze`, `Pilz`, `Insekt`, `Vogel`, `Tier`, `Fisch`, `Boden`; frei erweiterbar. |
| `titel` | Meist der wissenschaftliche Name. |
| `name` | Deutscher Name, darf leer sein. |
| `tags` | Schlagwörter (laut Quellen). |
| `felder` | Liste `{name, wert}` freier Angaben, z. B. `Indikator`. Das Feld `Familie` (z. B. `Asteraceae`) gliedert die Startseite. |
| `taetigkeiten` | Liste `{name, monate}`: was in welchen Monaten geschieht, frei benannt, z. B. `{"name": "Aussaat", "monate": [3, 4]}`. Monate 1–12. |
| `text` | Markdown. Überschriften (`#`, `##`, `###`) gliedern die Seite in Abschnitte; leere Abschnitte sind erlaubt. Die Ebenen gelten relativ zur flachsten Überschrift der Seite (eine Seite nur aus `##` und `###` ist genauso gegliedert wie eine aus `#` und `##`). `[[Titel]]` verweist auf eine andere Seite. `![Text](medien/<id>)` zeigt ein Foto der Seite an dieser Stelle. Listenpunkte mit `[ ]` oder `[x]` (`- [ ] Erde holen`) sind Aufgaben zum Abhaken. |
| `geprueft` | Datum (JJJJ-MM-TT), an dem der Text zuletzt mit Quellen abgeglichen wurde, oder `null`. |
| `medien` | Fotos und Dateien der Seite, wie bei Einträgen (`medien/<seiten-id>/…`). Fotos optional mit `datum` (Aufnahme- oder Hinzufügedatum, für die Fotoreihe) und `ungefaehr: true`, wenn das Datum nur geschätzt ist (z. B. aus einer Überschrift „Mai 2024“ beim Notion-Import). `plan: true` kennzeichnet einen Lageplan eines Ortes (etwa eine Zeichnung mit nummerierten Töpfen); aktuell ist der mit dem neuesten `datum`, frühere bleiben erhalten. Dateien (`typ: "datei"`, z. B. PDF) haben zusätzlich `name`, den ursprünglichen Dateinamen; im Archiv behalten sie dessen Endung. |
| `listen` | Optional: Auswahllisten `{name, werte}`, z. B. `{"name": "Standort", "werte": ["Halbschatten"]}`. Angebotene Werte einer Liste sind die aus den Vorlagen und alle, die auf irgendeiner Seite vorkommen. |
| `status`, `beginn`, `ende` | Nur bei Projekten: `"geplant"`, `"aktiv"`, `"pausiert"` oder `"abgeschlossen"`; Daten als JJJJ-MM-TT oder `null`. |
| `verknuepft` | Nur bei Projekten: ids verknüpfter Orte und Seiten. Verweise `[[Titel]]` im Text zählen ebenfalls. |
| `titelbild` | Optional: id des Fotos aus `medien`, das oben auf der Seite steht. Fehlt es, gilt das erste Foto. |
| `lage` | Nur bei Orten: `"draussen"` oder `"drinnen"`. |
| `bereich` | Nur bei Orten, optional: `"eigen"` (eigener Garten, zu Hause) oder `"auswaerts"`. Fehlt er, gilt der des übergeordneten Ortes; sonst ist er offen. Den Ort „Eigener Garten“, den das Einsetzen eines Lageplans anbietet, legt die App mit der festen id `ort-eigener-garten` an, damit er auf zwei Geräten derselbe ist. |
| `koordinaten` | Nur bei Orten: `null` oder `{lat, lon, genauigkeit_m}`. Fehlen sie, gilt die Stelle des übergeordneten Ortes. |
| `in` | Nur bei Orten: id des übergeordneten Ortes (z. B. ein Topf auf der Terrasse) oder `null`. |
| `erstellt`, `geaendert`, `autor`, `bearbeitet_von` | wie bei Einträgen. |
| `fassung` | UUID dieses Standes; jede Änderung bekommt eine neue. |
| `vorfahren` | ids früherer Stände (die letzten 1000). |
| `verlauf` | ältere Stände: `{fassung, geaendert, bearbeitet_von, inhalt}`; `inhalt` enthält die Felder `typ` bis `medien` sowie `lage`, `bereich`, `koordinaten`, `in`, `titelbild`, `listen`, `status`, `beginn`, `ende`, `verknuepft`. |
| `konflikt` | `null` oder ein Stand wie in `verlauf`: eine gleichzeitig auf einem anderen Gerät entstandene Fassung, die noch zusammengeführt werden muss. |
| `geloescht` | Grabstein wie bei Einträgen. |

### Zuordnung der Tätigkeiten (`taetigkeits_kategorien`)

`{geaendert, zuordnung: {"<Tätigkeit>": "saeen" | "ernten" | "beobachten"}}`. Legt fest, unter
welcher Überschrift eine Tätigkeit auf der Startseite erscheint. Fehlt eine Tätigkeit, schlägt
die App nach dem Namen vor (Aussaat, Pflanzen → Säen; Ernte, Sammeln → Ernten; sonst Beobachten).
Beim Zusammenführen gewinnt die neuere Zuordnung (`geaendert`). Das Feld ist optional.

### Abgeleitete Tags (nicht im Archiv)

Die App filtert zusätzlich mit Tags, die sie beim Filtern selbst bildet und **nicht speichert**:
`beobachtung` für jeden Eintrag, `markierung` für Markierungen, und für jede verknüpfte Art
`art` (bzw. `thema`), ihre Gruppe in Kleinbuchstaben und die Tags ihrer Seite; Seiten tragen
`gelesen`, `art`/`thema` und ihre Gruppe. Einträge an einem bekannten Ort tragen `ort`, den Namen
des Ortes und die Namen der übergeordneten Orte (Kleinbuchstaben, Leerzeichen als `-`) sowie die
Tags des Ortes; Einträge in einem Projekt tragen `projekt` und den Namen des Projekts. Auswahllisten
ergeben Tags der Form `name:wert` (z. B. `standort:halbschatten`), die Beobachtungen von ihren Arten
erben. Orte selbst tragen `ort`, `draussen`/`drinnen`, ihren Namen, die Namen der
übergeordneten Orte, ihre Tags sowie Gruppe und Tags der Arten, die dort stehen. Wer das Archiv
auswertet, kann sie aus `arten`, `ort_seite` und `seiten` genauso bilden. In `tags` stehen nur
selbst vergebene Tags.

### Zeitleiste eines Ortes (nicht im Archiv)

Überschriften im Text eines Ortes, die eine Jahreszahl und eine Jahreszeit nennen („2024 Sommer“,
„2024/2025 Winter“, „Frühjahr 2025“), gelten als Durchgänge; die darin per `[[Titel]]` verlinkten
Arten sind die Bepflanzung dieses Durchgangs. Der Winter gehört zum Jahr, in dem er beginnt.

### Vorlagen (`vorlagen[]`)

`{id, gruppe, typ, ueberschriften: [{ebene, titel}], taetigkeiten, felder, erstellt, geaendert}`.
Die Standardvorlagen haben feste ids (`vorlage-pflanze`, `vorlage-pilz`, …, `vorlage-ort`).

## Aus Notion übernommene Seiten

Seiten aus einem Notion-Import haben als `id` die Notion-id (als UUID geschrieben). Ein zweiter
Import erkennt sie daran und ändert nichts. `fassung` und die ids der Fotos und Dateien sind aus
Notion-id und Inhalt berechnet: Zwei Geräte, die denselben Export laden, erzeugen dieselben Seiten.
Texte sind unverändert bis auf Folgendes: Notion-Links zwischen übernommenen Seiten sind `[[Titel]]`,
Bilder sind aus dem Text genommen und hängen an der Seite, Dateien stehen im Text als `📎 Name`.
Bei Arten ist eine Überschrift direkt unter den Eigenschaften, die keine Vorlagenüberschrift ist,
als deutscher Name (`name`) übernommen. `Aussaat`, `Ernte`, `Blütezeit` sind `taetigkeiten`;
Pflanzenfamilien aus `Tags` stehen im Feld `Familie`, die Verknüpfung zu Töpfen im Feld `Orte`
(als `[[Ort]]`).

## Zusammenführen (Merge)

1. Einträge werden über `id` erkannt. Nichts wird doppelt angelegt.
2. Gibt es eine `id` nur auf einer Seite, wird der Eintrag übernommen.
3. Gibt es sie auf beiden Seiten, gewinnt die Fassung mit dem späteren `geaendert`.
   Bei Gleichstand bleibt die vorhandene Fassung.
4. Medien werden über ihre `id` erkannt und nur kopiert, wenn sie fehlen.
5. Ein neuerer Grabstein (`geloescht: true`) löscht den Eintrag und seine Medien.
6. Verknüpfte Arten (`arten`) werden als Menge zusammengeführt: Was ein Gerät verknüpft
   hat, kommt dazu, auch wenn die Beobachtung sonst auf dem anderen Gerät neuer ist.
7. Seiten: Gleiche `fassung` → nichts zu tun. Steht die `fassung` der einen Seite in den
   `vorfahren` der anderen, ist die andere eine Weiterentwicklung und wird übernommen.
   Sonst wurde gleichzeitig geändert: Die neuere Fassung wird angezeigt, die andere als
   `konflikt` aufgehoben. Beim Zusammenführen wählt man je Abschnitt Fassung A, B oder
   beide; beide Ausgangsfassungen bleiben im `verlauf`.
8. Vorlagen: Die neuere (`geaendert`) gewinnt.
9. Zuordnung der Tätigkeiten: Die neuere (`geaendert`) gewinnt als Ganzes.
10. Bekannte Orte werden wie Seiten zusammengeführt (Regel 7); `lage`, `bereich`, `koordinaten` und `in`
    sind Teil der Fassung. `ort_seite` eines Eintrags kommt mit der neueren Fassung des Eintrags.
11. Projekte werden wie Seiten zusammengeführt; `verknuepft` und `listen` werden beim
    Zusammenführen zweier Fassungen vereinigt, `projekte` eines Eintrags als Menge wie `arten`.

## Hinweise für die Auswertung

- Fotos werden in der App standardmäßig auf höchstens 2048 Pixel Kantenlänge
  verkleinert und als JPEG gespeichert. Dabei gehen EXIF-Daten verloren.
  Ort und Zeit stehen deshalb immer in `logbuch.json`, nicht im Bild.
- Videos liegen im vollständigen Archiv unverändert vor, so wie das Gerät sie
  aufgenommen hat, also gegebenenfalls mit Ortsangaben in den Videometadaten.
- Tonaufnahmen werden, soweit das Gerät es zulässt, ohne Rauschunterdrückung,
  Echounterdrückung und automatische Lautstärke aufgenommen, damit das
  Geräusch möglichst unverändert bleibt. Meist WebM/Opus oder MP4/AAC.
- Die ZIP-Datei ist unkomprimiert („stored“). Jedes ZIP-Programm kann sie öffnen.
  Die App liest beim Import auch ZIP-Dateien, die mit Kompression neu gepackt wurden,
  und auch eine einzelne `logbuch.json` ohne Medien.
