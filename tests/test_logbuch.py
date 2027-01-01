"""Tests für das Logbuch: Beobachtungen, Gelesen, Art markieren, Jahr, Archiv, Zusammenführen.

Jeder Test benutzt frische "Geräte" (Browser-Kontexte mit eigenem Speicher).
"""
import io
import json
import re
import zipfile

from playwright.sync_api import expect


# ---------------------------------------------------------------- Hilfen

def neue_seite(page, gruppe, titel, name=""):
    """Legt über das Menü der schwebenden Taste eine Seite an; sie öffnet sich im Bearbeiten-Modus."""
    page.click("#neu")
    page.click("#neu-seite")
    page.select_option("#n-gruppe", gruppe)
    page.fill("#n-titel", titel)
    if name:
        page.fill("#n-name", name)
    page.click("#n-anlegen")
    expect(page.locator(".seite-titel")).to_have_text(titel)


def abschnitt_schreiben(page, ueberschrift, text):
    page.locator(f'button[data-abschnitt="{ueberschrift}"]').first.click()
    page.fill("#a-text", text)
    page.click("#abschnitt-speichern")
    expect(page.locator("#abschnitt-formular")).to_have_count(0)


def gelesen_oeffnen(page, titel):
    """Im Reiter Gelesen eine Seite öffnen: Gruppe aufklappen (falls nach Gruppen), dann antippen."""
    gruppe = page.evaluate("t => sichtbareSeiten().find(s => s.titel.includes(t))?.gruppe", titel)
    d = page.locator(f'#g-liste details[data-gruppe="{gruppe}"]')
    if d.count() and d.get_attribute("open") is None:
        d.locator("summary").click()
    page.locator("#g-liste .seite-karte, #g-liste .start-seite", has_text=titel).first.click()


def monat_bis(page, monat):
    """Auf der Startseite zum Monat blättern (1–12)."""
    for _ in range(12):
        if page.evaluate("zustand.startMonat") == monat:
            return
        page.click("#m-vor")
    assert page.evaluate("zustand.startMonat") == monat


def tafel_schliessen(page):
    while page.locator("#tafel").is_visible():
        page.click("#tafel-zurueck")


def archiv_speichern(page, pfad):
    page.click("#menue-archiv")
    with page.expect_download() as dl:
        page.click("#export")
    dl.value.save_as(pfad)
    page.click("#reiter-start")
    return pfad


def archiv_laden(page, pfad):
    page.click("#menue-archiv")
    page.set_input_files("#import", str(pfad))
    expect(page.locator("#import-bericht .bericht")).to_be_visible()
    bericht = page.locator("#import-bericht").inner_text()
    page.click("#reiter-start")
    return bericht


def zustand(page, ausdruck):
    return page.evaluate(f"() => {ausdruck}")


# ---------------------------------------------------------------- Beobachtungen (bestehende Funktionen)

def test_beobachtung_anlegen_und_archiv_rundreise(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    p.click("#neu")
    p.click("#neu-beobachtung")
    expect(p.locator("#f-lat")).not_to_have_value("")          # Standort automatisch gemessen
    expect(p.locator("#f-wquelle")).to_have_value("open-meteo")  # Wetter automatisch geholt
    p.fill("#f-beob", "Drei Ameisenstraßen an der Mauer.")
    p.fill("#f-deut", "Vermutlich Lasius niger.")
    p.click("#editor-speichern")
    expect(p.locator("#liste .eintrag")).to_have_count(1)
    zip_pfad = archiv_speichern(p, tmp_path / "a.zip")

    b = geraet("Mira")
    bericht = archiv_laden(b.page, zip_pfad)
    assert "1 neu" in bericht
    expect(b.page.locator("#liste .eintrag-beob")).to_have_text("Drei Ameisenstraßen an der Mauer.")
    # Zweites Laden verdoppelt nichts
    bericht2 = archiv_laden(b.page, zip_pfad)
    assert "1 schon vorhanden" in bericht2
    expect(b.page.locator("#liste .eintrag")).to_have_count(1)


def test_altes_archiv_ohne_gelesen_bleibt_lesbar(geraet, tmp_path):
    """Archive aus der Zeit vor Gelesen (ohne seiten/vorlagen) müssen sich laden lassen."""
    alt = {"format": "logbuch-archiv", "version": 1, "exportiert": "2026-05-01T09:30:00+02:00", "anzahl_eintraege": 1,
           "eintraege": [{"id": "00000000-0000-4000-8000-000000000001", "erstellt": "2026-05-01T09:00:00+02:00",
                          "geaendert": "2026-05-01T09:00:00+02:00", "zeitpunkt": "2026-05-01T09:00:00+02:00",
                          "ort": None, "beobachtung": "Amsel singt auf dem Dach.", "deutung": "", "tags": ["vogel"],
                          "wetter": None, "medien": []}]}
    pfad = tmp_path / "alt.zip"
    with zipfile.ZipFile(pfad, "w") as z:
        z.writestr("logbuch.json", json.dumps(alt))
    a = geraet("Ada")
    assert "1 neu" in archiv_laden(a.page, pfad)
    expect(a.page.locator("#liste .eintrag-beob")).to_have_text("Amsel singt auf dem Dach.")


def test_auszug_laesst_ort_namen_und_wetter_weg(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    p.click("#neu")
    p.click("#neu-beobachtung")
    expect(p.locator("#f-wquelle")).to_have_value("open-meteo")
    p.fill("#f-beob", "Zitterzahn auf einem Stumpf.")
    p.click("#editor-speichern")
    p.click("#menue-archiv")
    p.click("#auszug-alle")
    with p.expect_download() as dl:
        p.click("#auszug-export")
    pfad = tmp_path / "auszug.zip"
    dl.value.save_as(pfad)
    daten = json.loads(zipfile.ZipFile(pfad).read("logbuch.json"))
    e = daten["eintraege"][0]
    assert e["ort"] is None and e["wetter"] is None and "autor" not in e
    assert set(daten["auszug"]["weggelassen"]) >= {"ort", "autor", "wetter"}


# ---------------------------------------------------------------- Gelesen

def test_seite_aus_vorlage_abschnittsweise_bearbeiten(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    # Alle Überschriften der Vorlage sind beim Bearbeiten da
    expect(p.locator('button[data-abschnitt="Essbare Pflanzenteile"]')).to_have_count(1)
    expect(p.locator('button[data-abschnitt="Nachbarschaft"]')).to_have_count(1)
    abschnitt_schreiben(p, "Essbare Pflanzenteile", "- Blütenblätter\n- Blätter in Maßen")
    p.click("#seite-bearbeiten")  # Fertig
    text = p.locator(".seite-text")
    expect(text.locator("h4", has_text="Essbare Pflanzenteile")).to_be_visible()
    expect(text.locator("li", has_text="Blütenblätter")).to_be_visible()
    # Elternabschnitt bleibt sichtbar, leere Abschnitte sind beim Lesen ausgeblendet
    expect(text.locator("h3", has_text="Essbarkeit")).to_be_visible()
    expect(text.locator("h4", has_text="Wirkstoffe")).to_have_count(0)
    # Herkunft: Gelesenes mit Prüfdatum
    expect(p.locator(".herkunft")).to_contain_text("noch nicht geprüft")
    p.click("#heute-geprueft")
    expect(p.locator(".herkunft")).to_contain_text("zuletzt geprüft am")
    tafel_schliessen(p)
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste .start-seite")).to_have_count(1)
    expect(p.locator("#g-liste")).to_contain_text("Calendula officinalis")
    expect(p.locator("#g-liste")).not_to_contain_text("Ringelblume")  # Lernmodus: deutscher Name erst auf der Seite


def test_markdown_wird_sicher_dargestellt(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pilz", "Pleurotus ostreatus", "Austern-Seitling")
    boese = ("<script>window.boese = 1</script>\n<img src=x onerror=\"window.boese=2\">\n"
             "[klick](javascript:window.boese=3)\n**fett** und [Wikipedia](https://de.wikipedia.org/wiki/Austern-Seitling)\n"
             "<aside>\n💡 Hinweis aus Notion\n</aside>\n\n| Merkmal | Wert |\n| --- | --- |\n| Sporen | weiß |\n\n"
             # Notion-Muster: Liste mit eingerücktem Link, dessen Text selbst eine Adresse ist
             "- Flavonoide\n    \n    [https://de.wikipedia.org/wiki/Flavonoide](https://de.wikipedia.org/wiki/Flavonoide)\n    \n- Saponine\n"
             "Fußnote[[4]](https://de.wikipedia.org/wiki/Ringelblume#cite_note-4)")
    abschnitt_schreiben(p, "Hut", boese)
    p.click("#seite-bearbeiten")
    md = p.locator(".seite-text .md").first
    expect(md).to_contain_text("<script>window.boese = 1</script>")  # als Text, nicht ausgeführt
    assert zustand(p, "window.boese") is None
    assert p.locator(".seite-text script").count() == 0
    assert p.locator(".seite-text img").count() == 0
    assert p.locator('.seite-text a[href^="javascript"]').count() == 0
    expect(p.locator('.seite-text a[href="https://de.wikipedia.org/wiki/Austern-Seitling"]')).to_have_count(1)
    expect(p.locator(".seite-text strong", has_text="fett")).to_have_count(1)
    expect(p.locator(".seite-text .hinweiskasten")).to_contain_text("Hinweis aus Notion")
    expect(p.locator(".seite-text td", has_text="weiß")).to_have_count(1)
    expect(p.locator('.seite-text li a[href="https://de.wikipedia.org/wiki/Flavonoide"]')).to_have_count(1)
    expect(p.locator(".seite-text li", has_text="Saponine")).to_have_count(1)
    expect(p.locator('.seite-text a[href$="cite_note-4"]')).to_have_text("[4]")


def test_seitenlinks_und_fehlende_seite(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pflanze", "Stellaria media", "Vogelmiere")
    tafel_schliessen(p)
    neue_seite(p, "Boden", "Indikatorpflanzen")
    abschnitt_schreiben(p, "Quellen", "Stickstoffzeiger: [[Vogelmiere]] und [[Urtica dioica]]")
    p.click("#seite-bearbeiten")
    expect(p.locator(".seitenlink:not(.fehlt)", has_text="Vogelmiere")).to_have_count(1)
    expect(p.locator(".seitenlink.fehlt", has_text="Urtica dioica")).to_have_count(1)
    p.locator(".seitenlink", has_text="Vogelmiere").click()
    expect(p.locator(".seite-titel")).to_have_text("Stellaria media")


def test_kopf_mit_taetigkeiten_und_jahresliste(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    p.click("#kopf-bearbeiten")
    p.fill("#k-tags", "Begrenzt essbar, Heilpflanze")
    p.locator("#kopf-formular .chip", has_text="+ Aussaat").click()
    zeile = p.locator(".taet-zeile").first
    zeile.locator(".monat-chip", has_text="Mär").click()
    zeile.locator(".monat-chip", has_text="Apr").click()
    p.click("#kopf-speichern")
    expect(p.locator(".taetigkeit")).to_contain_text("März–April")
    expect(p.locator(".seite-kopfdaten")).to_contain_text("#heilpflanze")
    tafel_schliessen(p)

    # Der frühere Reiter Jahr steckt jetzt in „Möglichkeiten im Monat“ auf der Startseite
    p.click("#reiter-start")
    monat_bis(p, 4)
    expect(p.locator('#b-monat [data-kategorie="saeen"]')).to_contain_text("Calendula officinalis")
    expect(p.locator('#b-monat [data-kategorie="saeen"]')).to_contain_text("Aussaat")
    monat_bis(p, 7)
    expect(p.locator("#b-monat-inhalt")).not_to_contain_text("Calendula officinalis")
    # Filter über die Aufklappliste der Tags
    monat_bis(p, 3)
    p.click("#tag-menue-knopf")
    expect(p.locator("#tag-menue")).to_contain_text("Selbst vergeben")
    p.locator('#tag-menue [data-tag="heilpflanze"]').click()
    expect(p.locator("#tag-menue")).to_be_hidden()
    expect(p.locator("#tag-aktiv")).to_contain_text("#heilpflanze")
    expect(p.locator("#b-monat-inhalt")).to_contain_text("Calendula officinalis")
    p.click("#tag-menue-knopf")
    expect(p.locator('#tag-menue [data-tag="heilpflanze"]')).to_have_count(0)  # schon aktiv
    p.keyboard.press("Escape")
    expect(p.locator("#tag-menue")).to_be_hidden()


def test_vorlage_anpassen_wirkt_auf_neue_seiten(geraet):
    a = geraet("Ada")
    p = a.page
    p.click("#reiter-gelesen")
    p.click("#g-vorlagen")
    p.locator(".eintrag", has_text="Insekt").click()
    p.click("#v-ueberschrift-neu")
    p.locator(".vorlage-zeile input").last.fill("Fundorte bei uns")
    p.click("#v-speichern")
    tafel_schliessen(p)
    neue_seite(p, "Insekt", "Ocypus olens", "Schwarzer Moderkäfer")
    expect(p.locator('button[data-abschnitt="Fundorte bei uns"]')).to_have_count(1)
    expect(p.locator('button[data-abschnitt="Beziehungen zu anderen Arten"]')).to_have_count(1)
    assert p.locator("text=Nützling").count() == 0


def test_verlauf_und_wiederherstellen(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pilz", "Flammulina velutipes", "Samtfußrübling")
    abschnitt_schreiben(p, "Stiel", "samtig, dunkel")
    # Älteren Stand simulieren: letzte Änderung liegt eine Stunde zurück
    p.evaluate("""() => { const s = [...zustand.seiten.values()][0]; s.geaendert = '2026-12-01T10:00:00+01:00'; }""")
    abschnitt_schreiben(p, "Stiel", "samtig, dunkel, zur Basis schwarzbraun")
    expect(p.locator(".verlauf summary")).to_contain_text("frühere Fassung")
    p.locator(".verlauf summary").click()
    p.locator(".verlauf li button").first.click()
    expect(p.locator("#tafel")).to_contain_text("Nur zum Lesen")
    p.get_by_role("button", name="Ganze Fassung wiederherstellen").click()
    expect(p.locator(".seite-text")).to_contain_text("samtig, dunkel")
    expect(p.locator(".seite-text")).not_to_contain_text("schwarzbraun")


# ---------------------------------------------------------------- Art markieren

def test_art_markieren_bekannte_art(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    tafel_schliessen(p)
    p.click("#neu")
    p.click("#neu-markieren")
    p.fill("#artwahl-suche", "Ringel")
    p.locator(".art-zeile", has_text="Calendula officinalis").click()
    # Kompakter Editor: Zeit, Tags, Wetter, Deutung ausgeblendet; Art gesetzt; Ort gemessen
    expect(p.locator("#editor-titel")).to_have_text("Art markieren")
    expect(p.locator("#f-zeit")).to_be_hidden()
    expect(p.locator("#f-deut")).to_be_hidden()
    expect(p.locator("#f-arten")).to_contain_text("Calendula officinalis")
    expect(p.locator("#f-lat")).not_to_have_value("")
    p.click("#editor-speichern")
    karte = p.locator("#liste .eintrag").first
    expect(karte).to_contain_text("Markiert:")
    expect(karte).to_contain_text("Calendula officinalis")
    e = zustand(p, "[...zustand.eintraege.values()][0]")
    assert e["markierung"] is True and len(e["arten"]) == 1 and e["ort"]["lat"] == 52.5163
    # Auf der Seite der Art erscheint die eigene Beobachtung, getrennt vom Gelesenen
    p.click("#reiter-gelesen")
    gelesen_oeffnen(p, "Calendula")
    expect(p.locator("#eigene-beobachtungen")).to_contain_text("Eigene Beobachtungen (1)")
    expect(p.locator("#eigene-beobachtungen")).to_contain_text("Markiert, ohne Notiz.")


def test_neue_art_direkt_aus_der_suche(geraet):
    a = geraet("Ada")
    p = a.page
    p.click("#neu")
    p.click("#neu-markieren")
    p.fill("#artwahl-suche", "Pleurotus ostreatus")
    p.select_option("#artwahl-gruppe", "Pilz")
    p.click("#artwahl-anlegen")
    p.fill("#f-beob", "Grauer Hut an liegender Buche, Lamellen herablaufend.")
    p.click("#editor-speichern")
    p.click("#reiter-gelesen")
    expect(p.locator('#g-liste details[data-gruppe="Pilz"]')).to_contain_text("Pleurotus ostreatus")
    gelesen_oeffnen(p, "Pleurotus")
    expect(p.locator("#eigene-beobachtungen")).to_contain_text("Grauer Hut an liegender Buche")


def test_arten_im_vollen_editor_verknuepfen(geraet):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Vogel", "Passer domesticus", "Haussperling")
    tafel_schliessen(p)
    p.click("#neu")
    p.click("#neu-beobachtung")
    p.fill("#f-beob", "Ruhige Rufreihe an der Dachrinne.")
    p.click("#f-art-hinzu")
    p.locator(".art-zeile", has_text="Passer domesticus").click()
    expect(p.locator("#f-arten")).to_contain_text("Passer domesticus")
    p.click("#editor-speichern")
    expect(p.locator("#liste .eintrag-arten")).to_contain_text("Passer domesticus")
    # Suche findet den Eintrag über den Namen der Art
    p.fill("#suche", "Haussperling")
    expect(p.locator("#liste .eintrag")).to_have_count(1)


# ---------------------------------------------------------------- Archiv und Zusammenführen

def test_gelesen_reist_im_archiv_mit(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    neue_seite(p, "Pilz", "Auricularia auricula-judae", "Judasohr")
    abschnitt_schreiben(p, "Aussehen", "Außen behaart, innen glatt, gallertartig.")
    tafel_schliessen(p)
    pfad = archiv_speichern(p, tmp_path / "a.zip")
    namen = zipfile.ZipFile(pfad).namelist()
    assert any(re.match(r"seiten/Pilz/Auricularia-auricula-judae\.md", n) for n in namen), namen
    md = zipfile.ZipFile(pfad).read("seiten/Pilz/Auricularia-auricula-judae.md").decode()
    assert "Gelesenes aus Quellen" in md and "Außen behaart" in md
    daten = json.loads(zipfile.ZipFile(pfad).read("logbuch.json"))
    assert daten["anzahl_seiten"] == 1 and any(v["gruppe"] == "Vogel" for v in daten["vorlagen"])

    b = geraet("Mira")
    bericht = archiv_laden(b.page, pfad)
    assert "Gelesen: 1 neu" in bericht
    b.page.click("#reiter-gelesen")
    gelesen_oeffnen(b.page, "Auricularia")
    expect(b.page.locator(".seite-text")).to_contain_text("Außen behaart")
    # Standardvorlagen werden nicht doppelt angelegt
    assert zustand(b.page, "[...zustand.vorlagen.values()].filter(v => v.gruppe === 'Pilz').length") == 1


def test_weiterentwicklung_ueberschreibt_ohne_konflikt(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    neue_seite(a.page, "Pflanze", "Thymus vulgaris", "Thymian")
    abschnitt_schreiben(a.page, "Lichtbedarf", "Volle Sonne")
    tafel_schliessen(a.page)
    archiv_laden(b.page, archiv_speichern(a.page, tmp_path / "1.zip"))
    # Nur B ändert, A lädt: kein Konflikt, B gewinnt
    b.page.click("#reiter-gelesen")
    gelesen_oeffnen(b.page, "Thymus")
    b.page.click("#seite-bearbeiten")
    abschnitt_schreiben(b.page, "Lichtbedarf", "Volle Sonne, verträgt Trockenheit")
    tafel_schliessen(b.page)
    bericht = archiv_laden(a.page, archiv_speichern(b.page, tmp_path / "2.zip"))
    assert "1 aktualisiert" in bericht and "zusammenführen" not in bericht
    a.page.click("#reiter-gelesen")
    gelesen_oeffnen(a.page, "Thymus")
    expect(a.page.locator(".seite-text")).to_contain_text("verträgt Trockenheit")
    expect(a.page.locator("#konflikt-hinweis")).to_have_count(0)


def test_gleichzeitige_aenderung_abschnittsweise_zusammenfuehren(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    neue_seite(a.page, "Pilz", "Exidia nigricans", "Warziger Drüsling")
    abschnitt_schreiben(a.page, "Aussehen", "Schwarz, gallertartig")
    abschnitt_schreiben(a.page, "Lebensraum", "Totholz von Laubbäumen")
    tafel_schliessen(a.page)
    archiv_laden(b.page, archiv_speichern(a.page, tmp_path / "1.zip"))

    # Beide ändern denselben Abschnitt unterschiedlich, B ändert zusätzlich einen anderen
    a.page.click("#reiter-gelesen")
    gelesen_oeffnen(a.page, "Exidia")
    a.page.click("#seite-bearbeiten")
    abschnitt_schreiben(a.page, "Aussehen", "Schwarz, gallertartig\nOberfläche mit feinen Warzen")
    tafel_schliessen(a.page)
    b.page.click("#reiter-gelesen")
    gelesen_oeffnen(b.page, "Exidia")
    b.page.click("#seite-bearbeiten")
    abschnitt_schreiben(b.page, "Aussehen", "Schwarz, gallertartig\nTrocken krustig")
    abschnitt_schreiben(b.page, "Klima", "Auch bei Frost zu finden")
    tafel_schliessen(b.page)

    bericht = archiv_laden(a.page, archiv_speichern(b.page, tmp_path / "2.zip"))
    assert "zusammenführen" in bericht
    a.page.click("#reiter-gelesen")
    gelesen_oeffnen(a.page, "Exidia")
    expect(a.page.locator("#konflikt-hinweis")).to_be_visible()
    a.page.click("#zusammenfuehren-oeffnen")
    teil = a.page.locator('.zf-teil[data-teil="abschnitt:Aussehen"]')
    expect(teil).to_contain_text("Oberfläche mit feinen Warzen")
    expect(teil).to_contain_text("Trocken krustig")
    expect(teil.locator('[data-wahl="beide"]')).to_have_attribute("aria-pressed", "true")
    # Für "Klima" nur die Fassung mit Inhalt wählen
    klima = a.page.locator('.zf-teil[data-teil="abschnitt:Lebensraum / Klima"]')
    expect(klima).to_contain_text("Auch bei Frost")
    a.page.click("#zf-speichern")
    text = a.page.locator(".seite-text")
    expect(text).to_contain_text("Oberfläche mit feinen Warzen")
    expect(text).to_contain_text("Trocken krustig")
    expect(text).to_contain_text("Auch bei Frost zu finden")
    expect(text).to_contain_text("Totholz von Laubbäumen")
    expect(a.page.locator("#konflikt-hinweis")).to_have_count(0)
    assert zustand(a.page, "[...zustand.seiten.values()].find(s => s.titel === 'Exidia nigricans').verlauf.length") >= 2

    # B lädt das Ergebnis: Weiterentwicklung, kein neuer Konflikt
    tafel_schliessen(a.page)
    bericht_b = archiv_laden(b.page, archiv_speichern(a.page, tmp_path / "3.zip"))
    assert "zusammenführen" not in bericht_b
    b.page.click("#reiter-gelesen")
    gelesen_oeffnen(b.page, "Exidia")
    expect(b.page.locator(".seite-text")).to_contain_text("Oberfläche mit feinen Warzen")
    expect(b.page.locator("#konflikt-hinweis")).to_have_count(0)


def test_arten_verknuepfungen_werden_als_menge_zusammengefuehrt(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    neue_seite(a.page, "Vogel", "Corvus corone", "Rabenkrähe")
    tafel_schliessen(a.page)
    a.page.click("#neu")
    a.page.click("#neu-beobachtung")
    a.page.fill("#f-beob", "Zwei Krähen antworten auf unseren Ruf.")
    a.page.click("#editor-speichern")
    archiv_laden(b.page, archiv_speichern(a.page, tmp_path / "1.zip"))
    # B verknüpft die Art, A ändert danach nur den Text
    b.page.click("#reiter-logbuch")
    b.page.locator("#liste .eintrag").first.click()
    b.page.click("#f-art-hinzu")
    b.page.locator(".art-zeile", has_text="Corvus corone").click()
    b.page.click("#editor-speichern")
    a.page.wait_for_timeout(1100)
    a.page.click("#reiter-logbuch")
    a.page.locator("#liste .eintrag").first.click()
    a.page.fill("#f-beob", "Zwei Krähen antworten auf unseren Ruf, einmal nicht.")
    a.page.click("#editor-speichern")
    archiv_laden(a.page, archiv_speichern(b.page, tmp_path / "2.zip"))
    e = zustand(a.page, "[...zustand.eintraege.values()][0]")
    assert e["beobachtung"].endswith("einmal nicht.")  # neuerer Text bleibt
    assert len(e["arten"]) == 1                         # Verknüpfung von B kommt dazu


def test_oberflaeche_bei_handybreite_ohne_querscrollen(geraet):
    a = geraet("Ada")
    p = a.page
    for reiter in ["#reiter-start", "#reiter-orte", "#reiter-karte", "#reiter-gelesen", "#reiter-logbuch", "#menue-archiv"]:
        p.click(reiter)
        breite = p.evaluate("() => document.documentElement.scrollWidth")
        assert breite <= 400, (reiter, breite)


# ---------------------------------------------------------------- Stufe 2: Start, Tags, Karte

import datetime

MONAT = datetime.date.today().month
ANDERER_MONAT = MONAT % 12 + 1
MONATE_KURZ = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]


def seite_per_js(page, gruppe, titel, name="", tags=(), taetigkeiten=()):
    """Legt eine Seite direkt an (für Tests, die nicht das Anlegen selbst prüfen)."""
    return page.evaluate("""async ([gruppe, titel, name, tags, taet]) => {
      const s = seiteAusVorlage(vorlageFuer(gruppe), titel, name);
      s.tags = tags; s.taetigkeiten = taet;
      await seiteSpeichernRoh(s); allesZeichnen(); return s.id; }""",
        [gruppe, titel, name, list(tags), [{"name": n, "monate": m} for n, m in taetigkeiten]])


def eintrag_per_js(page, text, arten=(), markierung=False, tags=(), lat=52.5163, lon=13.3777):
    page.evaluate("""async ([text, arten, markierung, tags, lat, lon]) => {
      const e = { id: neueId(), erstellt: isoLokal(), geaendert: isoLokal(), zeitpunkt: isoLokal(),
        ort: { lat, lon, genauigkeit_m: 10, quelle: 'gps', name: '' }, beobachtung: text, deutung: '', tags, medien: [], arten };
      if (markierung) e.markierung = true;
      await db.setzen('eintraege', e); zustand.eintraege.set(e.id, e); allesZeichnen(); }""",
        [text, list(arten), markierung, list(tags), lat, lon])


def test_startseite_zeigt_moeglichkeiten_beobachtungen_und_gelesen(geraet):
    a = geraet("Ada")
    p = a.page
    seite_per_js(p, "Pflanze", "Calendula officinalis", "Ringelblume", taetigkeiten=[("Aussaat", [MONAT])])
    seite_per_js(p, "Pilz", "Flammulina velutipes", "Samtfußrübling", taetigkeiten=[("Fruchtkörper", [MONAT])])
    seite_per_js(p, "Pflanze", "Rubus fruticosus", "Brombeere", taetigkeiten=[("Ernte", [ANDERER_MONAT])])
    eintrag_per_js(p, "Amsel singt auf dem Dach.")
    expect(p.locator("#reiter-start")).to_have_attribute("aria-selected", "true")
    monat = p.locator("#b-monat")
    expect(monat.locator('[data-kategorie="saeen"]')).to_contain_text("Calendula officinalis")
    expect(monat.locator('[data-kategorie="beobachten"]')).to_contain_text("Flammulina velutipes")
    expect(monat.locator('[data-kategorie="ernten"]')).to_contain_text("nichts eingetragen")
    p.click("#m-vor")
    expect(monat.locator('[data-kategorie="ernten"]')).to_contain_text("Rubus fruticosus")
    expect(p.locator("#b-beob-zahl")).to_have_text("1")
    expect(p.locator("#liste .eintrag")).to_have_count(1)
    p.click("#reiter-gelesen")
    pflanze = p.locator('.gruppe-bereich[data-gruppe="Pflanze"]')
    expect(pflanze.locator("summary")).to_contain_text("2")
    pflanze.locator("summary").click()
    pflanze.locator(".start-seite", has_text="Rubus fruticosus").click()
    expect(p.locator(".seite-titel")).to_have_text("Rubus fruticosus")


def test_alle_beobachtungen_bleiben_erreichbar(geraet):
    a = geraet("Ada")
    p = a.page
    p.evaluate("""async () => {
      for (let i = 0; i < 30; i++) {
        const e = { id: neueId(), erstellt: isoLokal(), geaendert: isoLokal(), zeitpunkt: isoLokal(new Date(Date.now() - i * 60000)),
          ort: null, beobachtung: 'Eintrag ' + i, deutung: '', tags: [], medien: [] };
        await db.setzen('eintraege', e); zustand.eintraege.set(e.id, e);
      }
      allesZeichnen(); }""")
    p.click("#reiter-logbuch")
    expect(p.locator("#liste .eintrag")).to_have_count(25)
    expect(p.locator("#liste-mehr")).to_contain_text("noch 5")
    p.click("#liste-mehr")
    expect(p.locator("#liste .eintrag")).to_have_count(30)
    expect(p.locator("#liste-mehr")).to_be_hidden()


def test_suche_schlaegt_tags_vor_und_findet_ueber_arten(geraet):
    a = geraet("Ada")
    p = a.page
    pilz = seite_per_js(p, "Pilz", "Pleurotus ostreatus", "Austern-Seitling", tags=["essbar"])
    nessel = seite_per_js(p, "Pflanze", "Urtica dioica", "Große Brennnessel", tags=["heilpflanze"])
    eintrag_per_js(p, "Grauer Hut an Buche.", arten=[pilz], markierung=True)
    eintrag_per_js(p, "Dichter Bestand am Bach.", arten=[nessel])
    eintrag_per_js(p, "Nebel über der Wiese.")
    p.fill("#suche", "ess")
    vorschlag = p.locator("#suche-vorschlaege .vorschlag", has_text="#essbar")
    expect(vorschlag).to_be_visible()
    vorschlag.click()
    expect(p.locator("#tag-aktiv")).to_contain_text("#essbar")
    expect(p.locator("#suche")).to_have_value("")
    expect(p.locator("#liste .eintrag")).to_have_count(1)
    expect(p.locator("#liste")).to_contain_text("Grauer Hut an Buche.")
    expect(p.locator("#letzte-alle")).to_contain_text("1 von 3")
    # Abgeleitete Tags: Gruppe der Art und "markierung"
    p.locator("#tag-aktiv .chip", has_text="#essbar").click()
    expect(p.locator("#liste .eintrag")).to_have_count(3)
    p.fill("#suche", "markier")
    p.locator("#suche-vorschlaege .vorschlag", has_text="#markierung").click()
    expect(p.locator("#liste .eintrag")).to_have_count(1)


def test_karte_filtert_mit_tag_kombinationen(geraet):
    a = geraet("Ada")
    p = a.page
    pilz = seite_per_js(p, "Pilz", "Pleurotus ostreatus", "Austern-Seitling", tags=["essbar"])
    gift = seite_per_js(p, "Pilz", "Omphalotus olearius", "Ölbaumtrichterling", tags=["giftig"])
    beere = seite_per_js(p, "Pflanze", "Rubus fruticosus", "Brombeere", tags=["essbar"])
    eintrag_per_js(p, "Austernseitling", arten=[pilz], lat=52.51, lon=13.37)
    eintrag_per_js(p, "Trichterling", arten=[gift], lat=52.52, lon=13.38)
    eintrag_per_js(p, "Brombeeren", arten=[beere], lat=52.53, lon=13.39)
    p.click("#reiter-karte")
    p.wait_for_timeout(300)
    assert p.evaluate("karte.treffer.length") == 3
    for wort, tag in [("pil", "#pilz"), ("essb", "#essbar")]:
        p.fill("#suche", wort)
        p.locator("#suche-vorschlaege .vorschlag", has_text=tag).click()
    p.wait_for_timeout(300)
    assert p.evaluate("karte.treffer.length") == 1
    assert p.evaluate("zustand.eintraege.get(karte.treffer[0].id).beobachtung") == "Austernseitling"


def test_karte_monatsmodus_zeigt_was_gerade_dran_ist(geraet):
    a = geraet("Ada")
    p = a.page
    pilz = seite_per_js(p, "Pilz", "Pleurotus ostreatus", "Austern-Seitling", taetigkeiten=[("Ernte", [MONAT])])
    beere = seite_per_js(p, "Pflanze", "Rubus fruticosus", "Brombeere", taetigkeiten=[("Ernte", [ANDERER_MONAT]), ("Blüte", [MONAT])])
    eintrag_per_js(p, "Austernseitling", arten=[pilz], lat=52.51, lon=13.37)
    eintrag_per_js(p, "Brombeeren", arten=[beere], lat=52.53, lon=13.39)
    eintrag_per_js(p, "Ohne Art", lat=52.52, lon=13.38)
    p.click("#reiter-karte")
    p.check("#km-an")
    p.select_option("#km-kat", "ernten")
    p.wait_for_timeout(300)
    gezeigt = lambda: sorted(p.evaluate("karte.treffer.map(t => zustand.eintraege.get(t.id).beobachtung)"))
    assert gezeigt() == ["Austernseitling"]
    p.select_option("#km-kat", "beobachten")
    p.wait_for_timeout(300)
    assert gezeigt() == ["Brombeeren"]
    p.select_option("#km-monat", str(ANDERER_MONAT))
    p.select_option("#km-kat", "ernten")
    p.wait_for_timeout(300)
    assert gezeigt() == ["Brombeeren"]
    p.uncheck("#km-an")
    p.wait_for_timeout(300)
    assert len(gezeigt()) == 3


def test_tag_feld_schlaegt_vorhandene_tags_vor(geraet):
    a = geraet("Ada")
    p = a.page
    eintrag_per_js(p, "Tomaten wachsen.", tags=["growzelt"])
    p.click("#neu")
    p.click("#neu-beobachtung")
    p.click("#editor-mehr") if p.locator("#editor-mehr").is_visible() else None
    p.fill("#f-tags", "pilz, grow")
    p.locator("#f-tags-vorschlaege .vorschlag", has_text="#growzelt").click()
    expect(p.locator("#f-tags")).to_have_value("pilz, growzelt, ")


def test_taetigkeiten_zuordnen_und_mitnehmen(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    seite_per_js(a.page, "Pilz", "Flammulina velutipes", "Samtfußrübling", taetigkeiten=[("Fruchtkörper", [MONAT])])
    expect(a.page.locator('#b-monat [data-kategorie="beobachten"]')).to_contain_text("Flammulina")
    a.page.locator("#j-zuordnung > summary").click()
    a.page.locator('.zuordnung-zeile[data-taetigkeit="Fruchtkörper"] [data-zuordnen="ernten"]').click()
    a.page.click("#reiter-start")
    expect(a.page.locator('#b-monat [data-kategorie="ernten"]')).to_contain_text("Flammulina")
    pfad = archiv_speichern(a.page, tmp_path / "a.zip")
    daten = json.loads(zipfile.ZipFile(pfad).read("logbuch.json"))
    assert daten["taetigkeits_kategorien"]["zuordnung"]["Fruchtkörper"] == "ernten"
    archiv_laden(b.page, pfad)
    expect(b.page.locator('#b-monat [data-kategorie="ernten"]')).to_contain_text("Flammulina")


def test_gelesen_suche_schlaegt_tags_vor(geraet):
    a = geraet("Ada")
    p = a.page
    seite_per_js(p, "Pilz", "Pleurotus ostreatus", "Austern-Seitling", tags=["essbar", "totholz"])
    seite_per_js(p, "Pflanze", "Hedera helix", "Efeu", tags=["giftig"])
    p.click("#reiter-gelesen")
    p.fill("#g-suche", "tot")
    p.locator("#g-suche-vorschlaege .vorschlag", has_text="#totholz").click()
    expect(p.locator('#g-tags .chip[aria-pressed="true"]')).to_contain_text("#totholz")
    expect(p.locator("#g-liste .seite-karte")).to_have_count(1)
    expect(p.locator("#g-liste")).to_contain_text("Pleurotus ostreatus")


# ---------------------------------------------------------------- Stufe 3: bekannte Orte

def ort_per_js(page, titel, lage="draussen", in_id=None, koord=(52.5163, 13.3777), text=None):
    return page.evaluate("""async ([titel, lage, inId, koord, text]) => {
      const o = seiteAusVorlage(vorlageFuer('Ort'), titel);
      Object.assign(o, { typ: 'ort', gruppe: 'Ort', lage, in: inId,
        koordinaten: koord ? { lat: koord[0], lon: koord[1], genauigkeit_m: 5 } : null });
      if (text != null) o.text = text;
      await seiteSpeichernRoh(o); allesZeichnen(); return o.id; }""",
        [titel, lage, in_id, list(koord) if koord else None, text])


def eintrag_am_ort(page, text, ort_id, arten=(), markierung=False, zeitpunkt=None, foto=False):
    page.evaluate("""async ([text, ortId, arten, markierung, zeitpunkt, foto]) => {
      const e = { id: neueId(), erstellt: isoLokal(), geaendert: isoLokal(), zeitpunkt: zeitpunkt || isoLokal(),
        ort: { lat: 52.5163, lon: 13.3777, genauigkeit_m: 8, quelle: 'gps', name: '' },
        beobachtung: text, deutung: '', tags: [], medien: [], arten, ort_seite: ortId };
      if (markierung) e.markierung = true;
      if (foto) {
        const c = document.createElement('canvas'); c.width = c.height = 8;
        const blob = await new Promise(r => c.toBlob(r, 'image/png'));
        const m = { id: neueId(), eintragId: e.id, typ: 'foto', mime: 'image/png', name: 'x.png', blob };
        await db.setzen('medien', m); e.medien = [{ id: m.id, typ: 'foto', mime: 'image/png', bytes: blob.size }];
      }
      await db.setzen('eintraege', e); zustand.eintraege.set(e.id, e); allesZeichnen(); }""",
        [text, ort_id, list(arten), markierung, zeitpunkt, foto])


def jahreszeit_heute():
    heute = datetime.date.today()
    m, j = heute.month, heute.year
    if 3 <= m <= 5:
        return f"Frühling {j}"
    if 6 <= m <= 8:
        return f"Sommer {j}"
    if 9 <= m <= 11:
        return f"Herbst {j}"
    start = j if m == 12 else j - 1
    return f"Winter {start}/{str(start + 1)[2:]}"


def test_ort_anlegen_steht_auf_start_und_nicht_in_gelesen(geraet):
    a = geraet("Ada")
    p = a.page
    p.click("#neu")
    p.click("#neu-ort")
    p.fill("#no-titel", "Hochbeet am Zaun")
    p.click("#no-anlegen")
    expect(p.locator(".seite-titel")).to_have_text("Hochbeet am Zaun")
    expect(p.locator(".herkunft")).to_contain_text("Eigene Dokumentation")
    expect(p.locator(".gelesen-label")).to_have_text("Notizen")
    expect(p.locator("#ort-koord")).to_contain_text("52.51630")  # Standort übernommen
    tafel_schliessen(p)
    p.click("#reiter-orte")
    expect(p.locator('#b-orte [data-bereich="offen"]')).to_contain_text("Hochbeet am Zaun")
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste")).not_to_contain_text("Hochbeet")
    expect(p.locator("#g-gruppen .chip", has_text="Ort")).to_have_count(0)
    # Auch die Artenauswahl kennt keine Orte
    p.click("#neu")
    p.click("#neu-markieren")
    p.fill("#artwahl-suche", "Hochbeet")
    expect(p.locator(".art-zeile")).to_have_count(0)


def test_beobachtung_am_ort_mit_vorschlag_in_der_naehe(geraet):
    a = geraet("Ada")
    p = a.page
    nah = ort_per_js(p, "Topf am Fenster", koord=(52.5164, 13.3778))
    ort_per_js(p, "Teich im Park", koord=(52.60, 13.50))
    p.click("#neu")
    p.click("#neu-beobachtung")
    expect(p.locator("#f-lat")).not_to_have_value("")
    naehe = p.locator('#f-ortseite optgroup[label="In der Nähe"] option')
    expect(naehe).to_have_count(1)
    expect(naehe).to_contain_text("Topf am Fenster")
    p.locator("#f-ortseite-nah .chip", has_text="Topf am Fenster").click()  # Vorschlag antippen
    expect(p.locator("#f-ortseite")).to_have_value(nah)
    expect(p.locator("#f-ortseite-nah .chip")).to_have_count(0)
    p.fill("#f-beob", "Erste Keimblätter.")
    p.click("#editor-speichern")
    expect(p.locator("#liste .eintrag").first.locator(".eintrag-ortseite")).to_have_text("Topf am Fenster")
    p.click("#reiter-orte")
    p.locator(f'#b-orte [data-ort="{nah}"]').click()
    zeit = p.locator(f'#ort-zeitleiste [data-zeit="{jahreszeit_heute()}"]')
    expect(zeit).to_contain_text("Erste Keimblätter.")
    # Von der Ortsseite aus: Beobachtung hier ist schon mit dem Ort verknüpft
    p.click("#ort-beobachtung")
    expect(p.locator("#f-ortseite")).to_have_value(nah)


def test_durchgaenge_arten_und_moeglichkeiten_mit_ort(geraet):
    a = geraet("Ada")
    p = a.page
    seite_per_js(p, "Pflanze", "Vaccinium myrtillus", "Heidelbeere", taetigkeiten=[("Ernte", [MONAT])])
    seite_per_js(p, "Pflanze", "Atriplex patula", "Spreizende Melde")
    text = ("# Bepflanzung und Bewohner\n\n## 2024 Sommer\n\n[[Vaccinium myrtillus]]\n\n[[Atriplex patula]]\n\n"
            "### Ernte\n\nAb Mitte Juli täglich eine Handvoll.\n\n## 2024/2025 Winter\n\n- Feldsalat\n\n"
            "# Substrat\n\n70 % saure Erde, 30 % Sand")
    ort = ort_per_js(p, "Kübel mit Heidelbeere", text=text)
    p.evaluate("id => seiteOeffnen(id)", ort)
    zeit = p.locator("#ort-zeitleiste")
    expect(zeit.locator('[data-zeit="Sommer 2024"]')).to_contain_text("Vaccinium myrtillus")
    expect(zeit.locator('[data-zeit="Sommer 2024"]')).to_contain_text("Atriplex patula")
    expect(zeit.locator('[data-zeit="Winter 2024/25"]')).to_contain_text("ohne verlinkte Arten")
    expect(zeit.locator(".zeit-gruppe").first).to_have_attribute("data-zeit", "Winter 2024/25")  # neueste oben
    expect(p.locator("#ort-arten")).to_contain_text("Vaccinium myrtillus")
    zeit.locator("a", has_text="Vaccinium myrtillus").click()
    expect(p.locator(".seite-titel")).to_have_text("Vaccinium myrtillus")
    expect(p.locator("#art-orte")).to_contain_text("Kübel mit Heidelbeere")
    tafel_schliessen(p)
    expect(p.locator('#b-monat [data-kategorie="ernten"]')).to_contain_text("an Kübel mit Heidelbeere")


def test_verschachtelte_orte_und_kartenebene(geraet):
    a = geraet("Ada")
    p = a.page
    terrasse = ort_per_js(p, "Terrasse", koord=(52.5170, 13.3780))
    kuebel = ort_per_js(p, "Kübel links", in_id=terrasse, koord=None)
    ort_per_js(p, "Küchenfenster", lage="drinnen", koord=None)
    p.click("#reiter-orte")
    expect(p.locator(f'#b-orte [data-ort="{kuebel}"]')).to_have_attribute("style", "--tiefe:1")
    expect(p.locator('#b-orte [data-bereich="drinnen"]')).to_contain_text("Küchenfenster")
    p.evaluate("id => seiteOeffnen(id)", terrasse)
    expect(p.locator("#ort-enthaelt")).to_contain_text("Kübel links")
    p.evaluate("id => seiteOeffnen(id)", kuebel)
    expect(p.locator("#ort-in")).to_contain_text("Terrasse")
    expect(p.locator("#ort-koord")).to_contain_text("vom übergeordneten Ort")
    p.click("#ort-auf-karte")
    expect(p.locator("#reiter-karte")).to_have_attribute("aria-selected", "true")
    p.wait_for_timeout(300)
    # Terrasse und Kübel teilen sich eine Stelle; das Küchenfenster hat keine Koordinaten
    assert p.evaluate("karte.treffer.filter(t => t.ort).length") == 2
    expect(p.locator("#karte-auswahl .ort-karte")).to_have_count(2)
    expect(p.locator("#karte-auswahl")).to_contain_text("Terrasse › Kübel links")
    p.uncheck("#ko-an")
    p.wait_for_timeout(300)
    assert p.evaluate("karte.treffer.filter(t => t.ort).length") == 0


def test_orte_geben_abgeleitete_tags(geraet):
    a = geraet("Ada")
    p = a.page
    minze = seite_per_js(p, "Pflanze", "Mentha spicata", "Grüne Minze", tags=["essbar"])
    terrasse = ort_per_js(p, "Terrasse")
    kuebel = ort_per_js(p, "Kübel links", in_id=terrasse, koord=None, text="## 2025 Sommer\n\n[[Mentha spicata]]")
    eintrag_am_ort(p, "Blattläuse an der Minze.", kuebel, arten=[minze])
    eintrag_per_js(p, "Amsel singt auf dem Dach.")
    # Ein Eintrag im Kübel erbt den Namen des übergeordneten Ortes
    p.fill("#suche", "terr")
    p.locator("#suche-vorschlaege .vorschlag", has_text="#terrasse").click()
    expect(p.locator("#liste .eintrag")).to_have_count(1)
    expect(p.locator("#b-orte-zahl")).to_have_text("2")
    p.locator("#tag-aktiv .chip", has_text="#terrasse").click()
    # Orte mit essbaren Arten
    p.fill("#suche", "essb")
    p.locator("#suche-vorschlaege .vorschlag", has_text="#essbar").click()
    expect(p.locator("#b-orte-zahl")).to_have_text("1 von 2")
    expect(p.locator("#b-orte")).to_contain_text("Kübel links")


def test_fotoreihe_und_ort_im_archiv(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    ort = ort_per_js(a.page, "Totholzstamm am Bach", text="# Beschreibung\n\nLiegt seit Jahren quer.")
    eintrag_am_ort(a.page, "Schwefelporling am Stamm.", ort, zeitpunkt="2025-10-04T11:00:00+02:00", foto=True)
    eintrag_am_ort(a.page, "Moos bedeckt die Nordseite.", ort, zeitpunkt="2026-03-12T09:00:00+01:00", foto=True)
    a.page.evaluate("id => seiteOeffnen(id)", ort)
    reihe = a.page.locator("#ort-fotoreihe figcaption")
    expect(reihe).to_have_count(2)
    expect(reihe.first).to_contain_text("2025")  # älteste links
    expect(a.page.locator('#ort-zeitleiste [data-zeit="Herbst 2025"]')).to_contain_text("Schwefelporling")
    expect(a.page.locator('#ort-zeitleiste [data-zeit="Frühling 2026"]')).to_contain_text("Moos bedeckt")
    tafel_schliessen(a.page)
    pfad = archiv_speichern(a.page, tmp_path / "a.zip")
    z = zipfile.ZipFile(pfad)
    daten = json.loads(z.read("logbuch.json"))
    assert daten["anzahl_orte"] == 1 and daten["anzahl_seiten"] == 0
    ort_json = next(s for s in daten["seiten"] if s.get("typ") == "ort")
    assert ort_json["koordinaten"]["lat"] == 52.5163 and ort_json["lage"] == "draussen"
    e = next(e for e in daten["eintraege"] if e.get("ort_seite"))
    assert e["ort_seite_name"] == "Totholzstamm am Bach"
    assert "orte/Totholzstamm-am-Bach.md" in z.namelist()
    assert "**Bekannter Ort:** Totholzstamm am Bach" in z.read("eintraege.md").decode()
    archiv_laden(b.page, pfad)
    b.page.click("#reiter-orte")
    expect(b.page.locator("#b-orte")).to_contain_text("Totholzstamm am Bach")
    expect(b.page.locator("#liste .eintrag").first.locator(".eintrag-ortseite")).to_have_text("Totholzstamm am Bach")
    assert b.page.evaluate("Object.keys(zustand.eintraege.values().next().value).includes('ort_seite_name')") is False


def test_zusammenfuehren_kennt_koordinaten_und_lage(geraet):
    a = geraet("Ada")
    teile = a.page.evaluate("""() => {
      const A = { titel: 'Beet', text: '', lage: 'draussen', koordinaten: { lat: 52.5, lon: 13.3 }, in: null };
      const B = { titel: 'Beet', text: '', lage: 'drinnen', koordinaten: { lat: 52.6, lon: 13.3 }, in: null };
      return seitenVergleich(A, B).teile.map(t => t.key); }""")
    assert "koordinaten" in teile and "lage" in teile


def test_auszug_mit_seiten_ohne_orte(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    pilz = seite_per_js(p, "Pilz", "Laetiporus sulphureus", "Schwefelporling", tags=["essbar"])
    ort = ort_per_js(p, "Totholzstamm am Bach")
    eintrag_am_ort(p, "Schwefelporling am Stamm.", ort, arten=[pilz])
    p.click("#menue-archiv")
    p.click("#auszug-alle")
    p.check("#a-seiten")
    expect(p.locator("#auszug-zusammenfassung")).to_contain_text("Seiten aus Gelesen")
    with p.expect_download() as dl:
        p.click("#auszug-export")
    pfad = tmp_path / "auszug.zip"
    dl.value.save_as(pfad)
    z = zipfile.ZipFile(pfad)
    daten = json.loads(z.read("logbuch.json"))
    assert [s["titel"] for s in daten["seiten"]] == ["Laetiporus sulphureus"]
    assert "verlauf" not in daten["seiten"][0] and "autor" not in daten["seiten"][0]
    e = daten["eintraege"][0]
    assert "ort_seite" not in e and "ort_seite_name" not in e  # Ort war nicht gewählt
    assert not any(n.startswith("orte/") for n in z.namelist())


# ---------------------------------------------------------------- Stufe 4: Notion-Import

import pathlib
import struct
import zlib


def kleines_png():
    """4×4 Pixel, grün; reicht, damit der Browser es als Bild öffnen kann."""
    roh = b"".join(b"\x00" + b"\x3c\x8c\x3c" * 4 for _ in range(4))
    teil = lambda typ, daten: struct.pack(">I", len(daten)) + typ + daten + struct.pack(">I", zlib.crc32(typ + daten) & 0xFFFFFFFF)
    return b"\x89PNG\r\n\x1a\n" + teil(b"IHDR", struct.pack(">IIBBBBB", 4, 4, 8, 2, 0, 0, 0)) + teil(b"IDAT", zlib.compress(roh)) + teil(b"IEND", b"")


# Erfundene Seiten im Format eines Notion-Exports "Markdown & CSV" (Ordner ohne id, wie in neueren Exporten)
UEB, CAL, KUE, FRA, OHR, KOMP, VORL, PROJ, DB, VERL = (c * 32 for c in "123456789a")


def notion_export(pfad, verschachtelt=False):
    g = "Privat und Geteilt/"
    dateien = {
        f"{g}Garten {UEB}.md": f"""# Garten

# Pflanzen

## Krautige Pflanzen

[Calendula officinalis](Garten/Calendula%20officinalis%20{CAL}.md)

# Töpfe

[Kübel Süd](Garten/K%C3%BCbel%20S%C3%BCd%20{KUE}.md)

[Topf Vorlage](Garten/Topf%20Vorlage%20{VORL}.md)

# Insekten

[Forficula auricularia](Garten/Forficula%20auricularia%20{OHR}.md)

# Sonstiges

[Wurmkompost](Garten/Wurmkompost%20{KOMP}.md)

[Garten im Verlauf](Garten/Garten%20im%20Verlauf%20{VERL}.md)
""",
        f"{g}Garten/Calendula officinalis {CAL}.md": f"""# Calendula officinalis

Verantwortliche/-r: Konto A
Tags: Asteraceae, Begrenzt essbar, Heilpflanze
Erstellt am: 2. August 2024 16:29
Aussaat: April, März
Blütezeit: Juni, Juli, Fruchtbarer Boden
Topf (1): Kübel Süd, Indoor
Indikator: Lehmig

# Ringelblume

# Essbarkeit

Blüten essbar.

![IMG_1.png](Calendula%20officinalis/IMG_1.png)

# Quellen

[Mischkultur.pdf](Calendula%20officinalis/Mischkultur.pdf)

Verträgt sich mit [Forficula auricularia](https://app.notion.com/p/Forficula-auricularia-{OHR}?pvs=21) und steht im [Kübel Süd](K%C3%BCbel%20S%C3%BCd%20{KUE}.md).
""",
        f"{g}Garten/Calendula officinalis/IMG_1.png": kleines_png(),
        f"{g}Garten/Calendula officinalis/Mischkultur.pdf": b"%PDF-1.4\n% erfundene Tabelle\n%%EOF\n",
        f"{g}Garten/Kübel Süd {KUE}.md": f"""# Kübel Süd

Erstellt am: 1. Mai 2024 10:00

# Bepflanzung

## 2024 Sommer

[Calendula officinalis](Calendula%20officinalis%20{CAL}.md)

## 2024/2025 Winter

- Feldsalat

# Substrat

Kompost und Sand
""",
        f"{g}Garten/Kübel Süd/Fragaria vesca {FRA}.md": "# Fragaria vesca\n\nAussaat: März\n\n# Walderdbeere\n\n# Standort\n\nHalbschatten.\n",
        f"{g}Garten/Forficula auricularia {OHR}.md": "# Forficula auricularia\n\nVerantwortliche/-r: Konto B\n\n# Gemeiner Ohrwurm\n\n# Lebensraum\n\nUnter Rinde.\n",
        f"{g}Garten/Wurmkompost {KOMP}.md": "# Wurmkompost\n\nVerantwortliche/-r: Konto A\n\nWürmer mögen Kaffeesatz.\n",
        f"{g}Garten/Topf Vorlage {VORL}.md": "# Topf Vorlage\n\n# Bepflanzung\n\n## Jahr Jahreszeit\n",
        f"{g}Garten/Garten im Verlauf {VERL}.md": "# Garten im Verlauf\n\n# Mai 2024\n\n![a.png](Garten%20im%20Verlauf/a.png)\n\n# Juli 2024\n\n![b.png](Garten%20im%20Verlauf/b.png)\n\n# März 2025\n\n![c.png](Garten%20im%20Verlauf/c.png)\n",
        f"{g}Garten/Garten im Verlauf/a.png": kleines_png(),
        f"{g}Garten/Garten im Verlauf/b.png": kleines_png(),
        f"{g}Garten/Garten im Verlauf/c.png": kleines_png(),
        f"{g}Projekte {DB}.csv": "\ufeffProjektname,Status,Daten\nHochbeet bauen,Erledigt,\n",
        f"{g}Projekte/Hochbeet bauen {PROJ}.md": "# Hochbeet bauen\n\nStatus: Erledigt\nFällig: 3. Mai 2024\n\n- [x] Holz kaufen\n- [ ] Erde holen\n",
    }
    puffer = pathlib.Path(pfad)
    with zipfile.ZipFile(puffer, "w", zipfile.ZIP_DEFLATED) as z:
        for name, inhalt in dateien.items():
            z.writestr(name, inhalt)
    if verschachtelt:  # neuere Exporte: die eigentliche ZIP steckt in einer ZIP
        innen = puffer.read_bytes()
        with zipfile.ZipFile(puffer, "w") as z:
            z.writestr("Export-Part-1.zip", innen)
    return puffer


def notion_laden(page, pfad):
    page.click("#menue-archiv")
    page.set_input_files("#notion-import", str(pfad))
    expect(page.locator("#ni-uebernehmen")).to_be_visible(timeout=15000)


def zeile(page, nid):
    return page.locator(f'.ni-zeile[data-nid="{nid}"]')


def seite_nach_titel(page, titel):
    return page.evaluate("t => JSON.parse(JSON.stringify([...zustand.seiten.values()].find(s => s.titel === t) || null))", titel)


def test_notion_import_vorschlag_und_uebernahme(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    notion_laden(p, notion_export(tmp_path / "export.zip"))
    # Vorschläge: Gruppen aus den Überschriften der Übersicht, Töpfe als Orte, Vorlagen und Projekte ohne Haken
    erwartet = {CAL: ("art:Pflanze", True), KUE: ("ort", True), FRA: ("art:Pflanze", True), OHR: ("art:Insekt", True),
                KOMP: ("thema:Zusammenhänge", True), VERL: ("ort", True), VORL: ("ort", False), PROJ: ("notiz", False), UEB: ("thema:Zusammenhänge", False)}
    for nid, (kat, an) in erwartet.items():
        expect(zeile(p, nid).locator(".ni-kat")).to_have_value(kat)
        assert zeile(p, nid).locator(".ni-haken").is_checked() == an, nid
    expect(zeile(p, CAL)).to_contain_text("1 Foto · 1 Datei")
    expect(p.locator("#ni-uebernehmen")).to_have_text("6 Seiten übernehmen")
    p.fill('[data-konto="Konto A"]', "Ada")
    p.click("#ni-uebernehmen")
    bericht = p.locator("#ni-bericht")
    expect(bericht).to_contain_text("4 Seiten in Gelesen, 2 bekannte Orte übernommen; 4 Fotos, 1 Datei.")
    expect(bericht).to_contain_text("1 Hinweise")

    cal = seite_nach_titel(p, "Calendula officinalis")
    assert cal["typ"] == "art" and cal["gruppe"] == "Pflanze" and cal["name"] == "Ringelblume"
    assert cal["id"] == "22222222-2222-2222-2222-222222222222"  # Notion-id bleibt die id
    assert sorted(cal["tags"]) == ["begrenzt-essbar", "heilpflanze", "indoor"]
    felder = {f["name"]: f["wert"] for f in cal["felder"]}
    assert felder == {"Familie": "Asteraceae", "Blütezeit": "Fruchtbarer Boden", "Indikator": "Lehmig",
                      "Wuchsform": "Krautige Pflanzen", "Orte": "[[Kübel Süd]]"}
    assert {t["name"]: t["monate"] for t in cal["taetigkeiten"]} == {"Aussaat": [3, 4], "Blütezeit": [6, 7]}
    assert cal["autor"] == "Ada" and cal["erstellt"].startswith("2024-08-02T16:29")
    assert sorted(m["typ"] for m in cal["medien"]) == ["datei", "foto"]
    assert next(m for m in cal["medien"] if m["typ"] == "datei")["name"] == "Mischkultur.pdf"
    for stueck in ["[[Forficula auricularia]]", "[[Kübel Süd]]", "📎 Mischkultur.pdf", "# Essbarkeit"]:
        assert stueck in cal["text"], stueck
    assert "Ringelblume" not in cal["text"]
    foto = next(m for m in cal["medien"] if m["typ"] == "foto")
    assert f"![IMG_1.png](medien/{foto['id']})" in cal["text"]  # Bild bleibt an seiner Stelle im Text
    assert seite_nach_titel(p, "Forficula auricularia")["autor"] == "Konto B"
    assert {f["name"]: f["wert"] for f in seite_nach_titel(p, "Fragaria vesca")["felder"]}["Orte"] == "[[Kübel Süd]]"

    p.click("#ni-fertig")
    # Der Kübel ist ein Ort mit Zeitleiste; die Erdbeere im Ordner des Kübels gehört dazu
    p.evaluate(f"seiteOeffnen('{'33333333-3333-3333-3333-333333333333'}')")
    expect(p.locator('#ort-zeitleiste [data-zeit="Sommer 2024"]')).to_contain_text("Calendula officinalis")
    expect(p.locator("#ort-arten")).to_contain_text("Fragaria vesca")
    tafel_schliessen(p)
    # Die Fotoreihe kennt die Monate aus den Überschriften, als ungefähre Angabe
    p.evaluate("seiteOeffnen('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa')")
    expect(p.locator("#ort-fotoreihe figcaption")).to_have_text(["ca. Mai 2024", "ca. Juli 2024", "ca. März 2025"])
    tafel_schliessen(p)
    # Projekte bleiben draußen, Orte stehen nicht in Gelesen
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste .start-seite")).to_have_count(4)
    expect(p.locator("#b-notion")).to_be_hidden()

    # Ein zweiter Import doppelt nichts
    notion_laden(p, notion_export(tmp_path / "export2.zip"))
    expect(zeile(p, CAL)).to_contain_text("schon übernommen")
    p.click("#ni-uebernehmen")
    expect(p.locator("#ni-bericht")).to_contain_text("6 schon vorhanden")
    assert p.evaluate("[...zustand.seiten.values()].filter(s => s.titel === 'Calendula officinalis').length") == 1


def test_notion_projekte_als_eigener_bereich(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    notion_laden(p, notion_export(tmp_path / "export.zip", verschachtelt=True))
    p.check("#ni-notizen")
    expect(zeile(p, PROJ).locator(".ni-haken")).to_be_checked()
    expect(zeile(p, PROJ)).to_contain_text("aus „Projekte“")
    p.click("#ni-uebernehmen")
    expect(p.locator("#ni-bericht")).to_contain_text("1 aus Notion")
    p.click("#ni-fertig")
    p.click("#reiter-logbuch")
    expect(p.locator("#b-notion")).to_be_visible()
    p.locator("#b-notion > summary").click()
    p.locator("#b-notion-inhalt .start-seite", has_text="Hochbeet bauen").click()
    expect(p.locator(".herkunft")).to_contain_text("Aus Notion übernommen")
    expect(p.locator(".felder")).to_contain_text("Erledigt")
    tafel_schliessen(p)
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste")).not_to_contain_text("Hochbeet bauen")


def test_datei_reist_im_archiv_mit(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    notion_laden(a.page, notion_export(tmp_path / "export.zip"))
    a.page.click("#ni-uebernehmen")
    a.page.click("#ni-fertig")
    pfad = archiv_speichern(a.page, tmp_path / "archiv.zip")
    z = zipfile.ZipFile(pfad)
    daten = json.loads(z.read("logbuch.json"))
    cal = next(s for s in daten["seiten"] if s["titel"] == "Calendula officinalis")
    datei = next(m for m in cal["medien"] if m["typ"] == "datei")
    assert datei["name"] == "Mischkultur.pdf" and datei["datei"].endswith(".pdf")
    assert z.read(datei["datei"]).startswith(b"%PDF")
    archiv_laden(b.page, pfad)
    b.page.evaluate("seiteOeffnen('22222222-2222-2222-2222-222222222222')")
    link = b.page.locator("#seite-dateien a", has_text="Mischkultur.pdf")
    expect(link).to_have_attribute("download", "Mischkultur.pdf")


def test_notion_monate_und_daten(geraet):
    a = geraet("Ada")
    r = a.page.evaluate("""() => ({
      m: notionMonate('Mai, Jan., Dezember, Halbschatten'),
      d1: notionDatum('2. August 2024 16:29'), d2: notionDatum('August 2, 2024 4:29 PM'), d3: notionDatum('2024-08-02'),
      leer: notionDatum('irgendwann'),
      z: notionSeiteZerlegen('# Titel\\n\\nTags: a, b\\nAussaat: März\\n\\nText: kein Feld, weil im Rumpf') })""")
    assert r["m"] == {"monate": [1, 5, 12], "rest": ["Halbschatten"]}
    assert r["d1"].startswith("2024-08-02T16:29") and r["d2"].startswith("2024-08-02T16:29") and r["d3"].startswith("2024-08-02")
    assert r["leer"] is None
    assert r["z"]["titel"] == "Titel" and r["z"]["props"] == [["Tags", "a, b"], ["Aussaat", "März"]]
    assert r["z"]["rumpf"].startswith("Text: kein Feld")


# ---------------------------------------------------------------- Lernmodus und Hervorhebungen aus Notion

def test_lernmodus_zeigt_deutsche_namen_erst_nach_antippen(geraet):
    a = geraet("Ada")
    p = a.page
    seite_per_js(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste")).to_contain_text("Calendula officinalis")
    expect(p.locator("#g-liste")).not_to_contain_text("Ringelblume")
    # Die Suche findet die Art auch über den deutschen Namen
    p.fill("#g-suche", "Ringelblume")
    expect(p.locator("#g-liste .seite-karte")).to_have_count(1)
    p.locator("#g-liste .seite-karte").click()
    expect(p.locator(".seite-name")).to_have_count(0)
    p.click("#name-zeigen")
    expect(p.locator(".seite-name")).to_have_text("Ringelblume")
    tafel_schliessen(p)
    # Ausgeschaltet: deutsche Namen wieder überall
    p.click("#menue-archiv")
    expect(p.locator("#e-lernmodus")).to_be_checked()
    p.uncheck("#e-lernmodus")
    p.click("#reiter-gelesen")
    p.fill("#g-suche", "")
    expect(p.locator("#g-liste")).to_contain_text("Ringelblume")


def test_html_hervorhebungen_aus_notion(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_per_js(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    p.evaluate("""async id => { await seiteAendern(id, n => { n.text = '# Nachbarschaft\\n\\n<u>Gute Nachbarn:</u> Möhre, <b>Kohl</b><br>Zwiebel\\n'; }); }""", sid)
    p.evaluate("id => seiteOeffnen(id)", sid)
    text = p.locator(".seite-text")
    expect(text.locator("u")).to_have_text("Gute Nachbarn:")
    expect(text.locator("strong")).to_have_text("Kohl")
    expect(text.locator("br")).to_have_count(1)
    expect(text).not_to_contain_text("<u>")


# ---------------------------------------------------------------- Pflegen: Familien, Lücken, Titelbild, Abschnitte, Koordinaten

def seite_mit_feldern(page, gruppe, titel, felder=(), taetigkeiten=(), text=None):
    return page.evaluate("""async ([gruppe, titel, felder, taet, text]) => {
      const s = seiteAusVorlage(vorlageFuer(gruppe), titel);
      s.felder = felder.map(([name, wert]) => ({ name, wert })); s.taetigkeiten = taet.map(([name, monate]) => ({ name, monate }));
      if (text != null) s.text = text;
      await seiteSpeichernRoh(s); allesZeichnen(); return s.id; }""", [gruppe, titel, [list(f) for f in felder], [list(t) for t in taetigkeiten], text])


def foto_an_seite(page, sid):
    return page.evaluate("""async id => {
      const c = document.createElement('canvas'); c.width = c.height = 8;
      const blob = await new Promise(r => c.toBlob(r, 'image/png'));
      const m = { id: neueId(), eintragId: id, typ: 'foto', mime: 'image/png', name: '', blob };
      await db.setzen('medien', m);
      await seiteAendern(id, n => { n.medien = [...(n.medien || []), { id: m.id, typ: 'foto', mime: 'image/png', bytes: blob.size }]; });
      return m.id; }""", sid)


def test_startseite_gliedert_nach_familien(geraet):
    a = geraet("Ada")
    p = a.page
    seite_mit_feldern(p, "Pflanze", "Calendula officinalis", [("Familie", "Asteraceae")])
    seite_mit_feldern(p, "Pflanze", "Tanacetum vulgare", [("Familie", "Asteraceae")])
    seite_mit_feldern(p, "Pflanze", "Thymus vulgaris", [("Familie", "Lamiaceae")])
    seite_mit_feldern(p, "Pflanze", "Epilobium tetragonum")
    seite_mit_feldern(p, "Pilz", "Pleurotus ostreatus", [("Familie", "Pleurotaceae")])
    p.click("#reiter-gelesen")
    pflanze = p.locator('.gruppe-bereich[data-gruppe="Pflanze"]')
    pflanze.locator("summary").click()
    bloecke = pflanze.locator(".familie-block")
    expect(bloecke).to_have_count(3)
    expect(bloecke.nth(0)).to_have_attribute("data-familie", "Asteraceae")
    expect(bloecke.nth(0).locator(".start-seite")).to_have_count(2)
    expect(bloecke.nth(1)).to_have_attribute("data-familie", "Lamiaceae")
    expect(bloecke.nth(2)).to_contain_text("Familie nicht eingetragen")
    expect(bloecke.nth(2)).to_contain_text("Epilobium tetragonum")


def test_luecken_nachpflegen(geraet):
    a = geraet("Ada")
    p = a.page
    seite_mit_feldern(p, "Pflanze", "Calendula officinalis", [("Familie", "Asteraceae")], [("Ernte", [6, 7])])
    seite_mit_feldern(p, "Pflanze", "Thymus vulgaris")
    p.click("#reiter-gelesen")
    p.locator("#g-pflegen > summary").click()
    familie = p.locator("#g-luecken .chip", has_text="ohne Familie")
    expect(familie).to_contain_text("1")
    expect(p.locator("#g-luecken .chip", has_text="ohne Ernte")).to_contain_text("1")
    familie.click()
    expect(p.locator("#g-liste .seite-karte")).to_have_count(1)
    expect(p.locator("#g-luecken-hinweis")).to_contain_text("1 Seite ohne Familie")
    # Antippen öffnet den Kopf mit leerem Feld "Familie"
    p.locator("#g-liste .seite-karte").click()
    feld = p.locator('#kopf-formular [data-feld="Familie"]')
    expect(feld).to_be_focused()
    feld.fill("Lamiaceae")
    p.click("#kopf-speichern")
    tafel_schliessen(p)
    expect(p.locator("#g-liste .seite-karte")).to_have_count(0)
    expect(familie).to_contain_text("0")
    # Ohne Ernte: die Tätigkeit ist schon angelegt, Monate antippen
    familie.click()
    p.locator("#g-luecken .chip", has_text="ohne Ernte").click()
    p.locator("#g-liste .seite-karte").click()
    zeile = p.locator("#kopf-formular .taet-zeile").last
    expect(zeile.locator("input").first).to_have_value("Ernte")
    zeile.locator(".monat-chip", has_text="Mai").click()
    p.click("#kopf-speichern")
    tafel_schliessen(p)
    expect(p.locator("#g-luecken .chip", has_text="ohne Ernte")).to_contain_text("0")


def test_titelbild_als_banner(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_mit_feldern(p, "Pflanze", "Calendula officinalis")
    erstes = foto_an_seite(p, sid)
    zweites = foto_an_seite(p, sid)
    p.evaluate("id => seiteOeffnen(id)", sid)
    expect(p.locator("#seite-banner")).to_have_attribute("data-medium", erstes)
    p.click("#seite-bearbeiten")
    p.locator(f'.titelbild-knopf[data-medium="{zweites}"]').click()
    expect(p.locator("#seite-banner")).to_have_attribute("data-medium", zweites)
    expect(p.locator(f'.titelbild-knopf[data-medium="{zweites}"]')).to_have_attribute("aria-pressed", "true")


def test_abschnitte_verschieben(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_mit_feldern(p, "Zusammenhänge", "Wurmkompost", text="# Würmer\n\nRote\n\n# Futter\n\n## Gut\n\nKaffeesatz\n\n## Schlecht\n\nZitrus\n\n# Ernte\n\nNach drei Monaten\n")
    p.evaluate("id => seiteOeffnen(id)", sid)
    p.click("#seite-bearbeiten")
    expect(p.locator('[data-hoch="Würmer"]')).to_be_disabled()
    expect(p.locator('[data-hoch="Gut"]')).to_be_disabled()      # nicht aus "Futter" hinaus
    p.locator('[data-hoch="Futter"]').click()                     # samt Unterabschnitten nach oben
    expect(p.locator('[data-hoch="Futter"]')).to_be_disabled()
    p.locator('[data-runter="Gut"]').click()
    expect(p.locator('[data-runter="Gut"]')).to_be_disabled()
    text = p.evaluate("id => zustand.seiten.get(id).text", sid)
    reihe = [z for z in text.split("\n") if z.startswith("#")]
    assert reihe == ["# Futter", "## Schlecht", "## Gut", "# Würmer", "# Ernte"], reihe
    assert "Kaffeesatz" in text.split("## Gut")[1]


def test_ort_koordinaten_nachtraeglich_messen(geraet):
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Fensterbank Küche", lage="drinnen", koord=None)
    p.evaluate("id => seiteOeffnen(id)", ort)
    expect(p.locator("#ort-koord")).to_contain_text("keine")
    p.click("#ort-hier-messen")
    expect(p.locator("#ort-koord")).to_contain_text("52.51630")
    assert p.evaluate("id => zustand.seiten.get(id).koordinaten.lat", ort) == 52.5163
    p.click("#ort-von-hand")
    expect(p.locator("#o-lat")).to_have_value("52.516300")


# ---------------------------------------------------------------- Stufe 5: Projekte, Aufgaben, Auswahllisten, Fotos im Text, Inhalt

def test_projekt_mit_orten_beobachtungen_und_aufgaben(geraet):
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Hochbeet am Zaun")
    seite_per_js(p, "Pflanze", "Calendula officinalis", "Ringelblume")
    p.click("#neu")
    p.click("#neu-projekt")
    p.fill("#np-titel", "Hochbeet bepflanzen")
    p.click("#np-anlegen")
    expect(p.locator(".herkunft")).to_contain_text("Projekt")
    expect(p.locator('#projekt-status [data-status="aktiv"]')).to_have_attribute("aria-pressed", "true")
    # Verknüpfen und Aufgaben schreiben
    p.click("#seite-bearbeiten")
    p.click("#kopf-bearbeiten")
    p.select_option("#pk-wahl", ort)
    p.click("#kopf-speichern")
    abschnitt_schreiben(p, "Aufgaben", "- [ ] Erde holen\n- [x] Holz kaufen\n- [ ] [[Calendula officinalis]] säen")
    p.click("#seite-bearbeiten")  # Bearbeiten beenden
    expect(p.locator("#projekt-verknuepft")).to_contain_text("Hochbeet am Zaun")
    expect(p.locator("#projekt-verknuepft")).to_contain_text("Calendula officinalis")  # auch über [[Link]] im Text
    expect(p.locator("#projekt-aufgaben")).to_contain_text("1 von 3 erledigt")
    # Abhaken direkt beim Lesen
    p.locator('.aufgabe-haken[aria-label="Erde holen"]').check()
    expect(p.locator("#projekt-aufgaben")).to_contain_text("2 von 3 erledigt")
    pid = p.evaluate("sichtbareProjekte()[0].id")
    assert "- [x] Erde holen" in p.evaluate("id => zustand.seiten.get(id).text", pid)
    # Beobachtung zum Projekt
    p.click("#projekt-beobachtung")
    expect(p.locator("#f-projekte")).to_contain_text("Hochbeet bepflanzen")
    p.fill("#f-beob", "Erde eingefüllt, 40 cm hoch.")
    p.click("#editor-speichern")
    expect(p.locator("#projekt-zeitleiste")).to_contain_text("Erde eingefüllt")
    tafel_schliessen(p)
    # Startseite, Tags und Gelesen
    p.locator("#b-projekte > summary").click()
    expect(p.locator(f'#b-projekte [data-projekt="{pid}"]')).to_contain_text("2/3 erledigt")
    expect(p.locator("#b-projekte-inhalt")).not_to_contain_text("null")
    p.fill("#suche", "hochbeet-be")
    p.locator("#suche-vorschlaege .vorschlag", has_text="#hochbeet-bepflanzen").click()
    expect(p.locator("#liste .eintrag")).to_have_count(1)
    expect(p.locator("#b-orte")).to_contain_text("Hochbeet am Zaun")  # verknüpfter Ort trägt den Projekt-Tag
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste")).not_to_contain_text("Hochbeet bepflanzen")


def test_abgeschlossene_projekte_eingeklappt_und_im_archiv(geraet, tmp_path):
    a, b = geraet("Ada"), geraet("Mira")
    pid = a.page.evaluate("""async () => { const p = seiteAusVorlage(vorlageFuer('Projekt'), 'Wurmkiste bauen');
      Object.assign(p, { typ: 'projekt', gruppe: 'Projekt', status: 'abgeschlossen', beginn: '2026-03-01', ende: '2026-05-01', verknuepft: [] });
      p.text = '# Aufgaben\\n\\n- [x] Kiste bohren\\n'; await seiteSpeichernRoh(p); allesZeichnen(); return p.id; }""")
    eintrag_per_js(a.page, "Erste Würmer eingezogen.")
    a.page.evaluate("async id => { const e = [...zustand.eintraege.values()][0]; e.projekte = [id]; await db.setzen('eintraege', e); allesZeichnen(); }", pid)
    a.page.locator("#b-projekte > summary").click()
    expect(a.page.locator("#b-projekte")).to_contain_text("Kein laufendes Projekt.")
    expect(a.page.locator("#projekte-fertig")).not_to_have_attribute("open", "")
    expect(a.page.locator("#projekte-fertig summary")).to_contain_text("1")
    pfad = archiv_speichern(a.page, tmp_path / "a.zip")
    z = zipfile.ZipFile(pfad)
    daten = json.loads(z.read("logbuch.json"))
    assert daten["anzahl_projekte"] == 1 and daten["anzahl_seiten"] == 0
    assert daten["eintraege"][0]["projekte_namen"] == ["Wurmkiste bauen"]
    assert "projekte/Wurmkiste-bauen.md" in z.namelist()
    assert "Aufgaben: 1 von 1 erledigt" in z.read("projekte/Wurmkiste-bauen.md").decode()
    archiv_laden(b.page, pfad)
    b.page.evaluate("id => seiteOeffnen(id)", pid)
    expect(b.page.locator("#projekt-zeitleiste")).to_contain_text("Erste Würmer eingezogen.")


def test_auswahllisten_aus_vorlage_und_filter(geraet):
    a = geraet("Ada")
    p = a.page
    # Vorlage bekommt eine Liste
    p.click("#reiter-gelesen")
    p.click("#g-vorlagen")
    p.locator(".eintrag", has_text="Pflanze").click()
    p.fill("#v-listen", "Standort: Sonne, Halbschatten, Schatten")
    p.click("#v-speichern")
    tafel_schliessen(p)
    minze = seite_per_js(p, "Pflanze", "Mentha spicata", "Grüne Minze")
    seite_per_js(p, "Pflanze", "Thymus vulgaris", "Thymian")
    eintrag_per_js(p, "Minze wuchert.", arten=[minze])
    p.evaluate("id => seiteOeffnen(id, { bearbeiten: true, kopf: true })", minze)
    zeile = p.locator('#k-listen .liste-zeile[data-liste="Standort"]')
    zeile.locator('[data-wert="Halbschatten"]').click()
    zeile.locator(".listen-neu").fill("feucht")
    zeile.locator(".listen-neu").press("Enter")
    # Eigene neue Liste
    p.fill("#k-liste-neu", "Vermehrung")
    p.click("#k-liste-dazu")
    neue = p.locator('#k-listen .liste-zeile[data-liste="Vermehrung"]')
    neue.locator(".listen-neu").fill("Ausläufer")
    neue.locator(".listen-neu").press("Enter")
    p.click("#kopf-speichern")
    expect(p.locator("#seite-listen")).to_contain_text("Halbschatten")
    expect(p.locator("#seite-listen")).to_contain_text("Ausläufer")
    listen = p.evaluate("id => zustand.seiten.get(id).listen", minze)
    assert {l["name"]: sorted(l["werte"]) for l in listen} == {"Standort": ["Halbschatten", "feucht"], "Vermehrung": ["Ausläufer"]}
    tafel_schliessen(p)
    # Neuer Wert steht auch bei anderen Seiten zur Wahl
    thymian = p.evaluate("sichtbareSeiten().find(s => s.titel === 'Thymus vulgaris').id")
    p.evaluate("id => seiteOeffnen(id, { bearbeiten: true, kopf: true })", thymian)
    expect(p.locator('#k-listen .liste-zeile[data-liste="Standort"] [data-wert="feucht"]')).to_be_visible()
    tafel_schliessen(p)
    # Filtern: die Beobachtung erbt den Listenwert der Art
    p.click("#reiter-start")
    p.fill("#suche", "halbsch")
    p.locator("#suche-vorschlaege .vorschlag", has_text="#standort:halbschatten").click()
    expect(p.locator("#liste .eintrag")).to_have_count(1)


def test_feld_in_auswahlliste_umwandeln(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_mit_feldern(p, "Pflanze", "Calendula officinalis", [("Indikator", "Lehmig, Volle Sonne"), ("Familie", "Asteraceae")])
    p.click("#reiter-gelesen")
    p.click("#g-vorlagen")
    p.select_option("#fl-feld", "Indikator")
    p.click("#fl-umwandeln")
    expect(p.locator(".toast")).to_contain_text("1 Seite, 1 Vorlage")
    s = p.evaluate("id => zustand.seiten.get(id)", sid)
    assert [f["name"] for f in s["felder"]] == ["Familie"]
    assert s["listen"] == [{"name": "Indikator", "werte": ["Lehmig", "Volle Sonne"]}]
    # Die Vorlage hat jetzt eine Liste statt des Feldes; neue Seiten bekommen kein leeres Feld mehr
    v = p.evaluate("vorlageFuer('Pflanze')")
    assert "Indikator" not in v["felder"] and any(l["name"] == "Indikator" for l in v["listen"])
    neu = seite_mit_feldern(p, "Pflanze", "Thymus vulgaris")
    p.evaluate("id => seiteOeffnen(id, { bearbeiten: true, kopf: true })", neu)
    expect(p.locator('#k-listen .liste-zeile[data-liste="Indikator"] [data-wert="Lehmig"]')).to_be_visible()


def test_foto_im_text_und_inhaltsverzeichnis(geraet):
    a = geraet("Ada")
    p = a.page
    text = "".join(f"# Abschnitt {i}\n\n" + "Zeile mit Text.\n\n" * 30 for i in range(1, 5))
    sid = seite_mit_feldern(p, "Zusammenhänge", "Wurmkompost", text=text)
    mid = foto_an_seite(p, sid)
    p.evaluate("id => seiteOeffnen(id)", sid)
    nav = p.locator("#seite-inhalt")
    expect(nav.locator("a")).to_have_count(4)
    # Zurück-Knopf erscheint beim Hochscrollen unterhalb des Verzeichnisses
    nav.locator("a", has_text="Abschnitt 4").click()
    p.wait_for_timeout(700)
    expect(p.locator("#zum-inhalt")).to_be_hidden()
    p.evaluate("document.querySelector('#tafel').scrollBy(0, -120)")
    expect(p.locator("#zum-inhalt")).to_be_visible()
    p.click("#zum-inhalt")
    expect(nav).to_be_in_viewport()
    expect(p.locator("#zum-inhalt")).to_be_hidden()
    # Foto in einen Abschnitt einfügen
    p.click("#seite-bearbeiten")
    p.locator('[data-abschnitt="Abschnitt 2"]').click()
    p.click("#a-foto")
    p.locator(f'#a-foto-wahl [data-medium="{mid}"]').click()
    assert f"![Foto](medien/{mid})" in p.locator("#a-text").input_value()
    p.click("#abschnitt-speichern")
    p.click("#seite-bearbeiten")
    expect(p.locator("#abschnitt-1 img.md-bild")).to_have_count(1)
    expect(p.locator(".seite-fotos .medium")).to_have_count(0)  # nicht doppelt in der Fotoleiste


def test_auswahllisten_vorschlaege_beim_tippen(geraet):
    a = geraet("Ada")
    p = a.page
    p.evaluate("""async () => { const s = seiteAusVorlage(vorlageFuer('Pflanze'), 'Calendula officinalis');
      s.listen = [{ name: 'Indikator', werte: ['Lehmig', 'Volle Sonne'] }]; await seiteSpeichernRoh(s); }""")
    thymian = seite_mit_feldern(p, "Pflanze", "Thymus vulgaris")
    p.evaluate("id => seiteOeffnen(id, { bearbeiten: true, kopf: true })", thymian)
    # Vorhandenen Listennamen vorschlagen
    p.fill("#k-liste-neu", "ind")
    p.locator("#k-liste-vorschlaege .vorschlag", has_text="Indikator").click()
    zeile = p.locator('#k-listen .liste-zeile[data-liste="Indikator"]')
    expect(zeile).to_be_visible()
    # Werte beim Tippen vorschlagen
    zeile.locator(".listen-neu").fill("sonn")
    zeile.locator(".vorschlaege .vorschlag", has_text="Volle Sonne").click()
    expect(zeile.locator('[data-wert="Volle Sonne"]')).to_have_attribute("aria-pressed", "true")
    # Andere Schreibweise ergibt keine Doppelung
    zeile.locator(".listen-neu").fill("lehmig")
    zeile.locator(".listen-neu").press("Enter")
    expect(zeile.locator('[data-wert="Lehmig"]')).to_have_attribute("aria-pressed", "true")
    expect(zeile.locator('[data-wert="lehmig"]')).to_have_count(0)
    p.click("#kopf-speichern")
    expect(p.locator("#seite-listen")).to_contain_text("Lehmig")
    listen = p.evaluate("id => zustand.seiten.get(id).listen", thymian)
    assert listen == [{"name": "Indikator", "werte": ["Volle Sonne", "Lehmig"]}]


# ---------------------------------------------------------------- Gliederung

def test_relative_ebenen_und_inhaltsverzeichnis_immer(geraet):
    a = geraet("Ada")
    p = a.page
    # Wie beim Austern-Seitling aus Notion: alles beginnt bei ##, "Lebensraum" ist leer
    text = "## Aussehen\n\n### Hut\n\nMuschelförmig\n\n## Lebensraum\n\n## Klima\n\n### Im Ökosystem\n\nTotholz\n\n### Kultursubstrat\n\nStroh\n"
    sid = seite_mit_feldern(p, "Pilz", "Pleurotus ostreatus", text=text)
    p.evaluate("id => seiteOeffnen(id)", sid)
    expect(p.locator("#seite-inhalt a")).to_have_count(5)             # auch Ebene 3; das leere "Lebensraum" fehlt beim Lesen
    expect(p.locator("#seite-inhalt li.ebene-1")).to_have_count(2)      # ## zählt als oberste Ebene
    expect(p.locator('.abschnitt-kopf.ebene-1 h3', has_text="Aussehen")).to_have_count(1)
    expect(p.locator('.abschnitt-kopf.ebene-2 h4', has_text="Hut")).to_have_count(1)
    # Klima samt Unterabschnitten unter Lebensraum einrücken
    p.click("#seite-bearbeiten")
    p.locator('[data-abschnitt="Klima"]').click()
    expect(p.locator("#a-ebene")).to_have_value("1")
    p.select_option("#a-ebene", "2")
    expect(p.locator("#a-mit-unter")).to_be_checked()
    p.click("#abschnitt-speichern")
    expect(p.locator('[data-abschnitt="Klima"]')).to_be_visible()
    reihe = [z for z in p.evaluate("id => zustand.seiten.get(id).text", sid).split("\n") if z.startswith("#")]
    assert reihe == ["# Aussehen", "## Hut", "# Lebensraum", "## Klima", "### Im Ökosystem", "### Kultursubstrat"], reihe
    p.click("#seite-bearbeiten")
    expect(p.locator('.abschnitt-kopf.ebene-1 h3', has_text="Lebensraum")).to_be_visible()  # jetzt mit Inhalt darunter
    # Auch eine Seite mit nur einem Abschnitt hat ein Verzeichnis
    eins = seite_mit_feldern(p, "Zusammenhänge", "Kurz", text="# Nur einer\n\nText\n")
    p.evaluate("id => seiteOeffnen(id)", eins)
    expect(p.locator("#seite-inhalt a")).to_have_count(1)


def test_abschnitt_darunter_einfuegen(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_mit_feldern(p, "Zusammenhänge", "Wurmkompost", text="# Würmer\n\nRote\n\n## Arten\n\nEisenia\n\n# Futter\n\nKaffeesatz\n")
    p.evaluate("id => seiteOeffnen(id)", sid)
    p.click("#seite-bearbeiten")
    p.locator('[data-darunter="Würmer"]').click()
    p.fill("#a-titel", "Pflege")
    p.click("#abschnitt-speichern")
    expect(p.locator('[data-abschnitt="Pflege"]')).to_be_visible()
    reihe = [z for z in p.evaluate("id => zustand.seiten.get(id).text", sid).split("\n") if z.startswith("#")]
    assert reihe == ["# Würmer", "## Arten", "# Pflege", "# Futter"], reihe


def test_vorlage_ziehen_und_einfuegen(geraet):
    a = geraet("Ada")
    p = a.page
    # Pflanzen-Vorlage hat jetzt gute und schlechte Nachbarn unter Nachbarschaft
    titel = p.evaluate("vorlageFuer('Pflanze').ueberschriften.map(u => u.ebene + ' ' + u.titel)")
    k = titel.index("2 Nachbarschaft")
    assert titel[k + 1:k + 3] == ["3 Gute Nachbarn", "3 Schlechte Nachbarn"]
    p.click("#reiter-gelesen")
    p.click("#g-vorlagen")
    p.locator(".eintrag", has_text="Zusammenhänge").click()
    zeilen = p.locator(".vorlage-zeile")
    expect(zeilen).to_have_count(1)
    # "+" fügt direkt darunter ein
    zeilen.first.locator(".einfuegen").click()
    expect(zeilen).to_have_count(2)
    expect(zeilen.nth(1).locator("input")).to_be_focused()
    zeilen.nth(1).locator("input").fill("Beobachtungen")
    zeilen.first.locator(".einfuegen").click()
    zeilen.nth(1).locator("input").fill("Hintergrund")
    werte = lambda: [zeilen.nth(i).locator("input").input_value() for i in range(zeilen.count())]
    assert werte() == ["Quellen", "Hintergrund", "Beobachtungen"]
    # Ziehen: "Quellen" nach ganz unten
    griff = zeilen.first.locator(".griff").bounding_box()
    ziel = zeilen.nth(2).bounding_box()
    p.mouse.move(griff["x"] + griff["width"] / 2, griff["y"] + griff["height"] / 2)
    p.mouse.down()
    p.mouse.move(griff["x"] + griff["width"] / 2, ziel["y"] + ziel["height"] * 0.8, steps=8)
    p.mouse.up()
    assert werte() == ["Hintergrund", "Beobachtungen", "Quellen"]
    # Pfeiltasten am Griff
    zeilen.nth(1).locator(".griff").focus()
    p.keyboard.press("ArrowUp")
    assert werte() == ["Beobachtungen", "Hintergrund", "Quellen"]
    expect(zeilen.first.locator(".griff")).to_be_focused()


def test_vorlage_pflanze_wird_einmal_nachgeruestet(geraet):
    a = geraet("Ada")
    r = a.page.evaluate("""async () => {
      // Zustand wie auf einem Gerät mit älterer Vorlage
      const v = vorlageFuer('Pflanze');
      const alt = { ...v, ueberschriften: v.ueberschriften.filter(u => !/nachbarn$/i.test(u.titel)) };
      await db.setzen('vorlagen', alt); zustand.vorlagen.set(alt.id, alt);
      await einstellungSetzen('anpassungen', []);
      await vorlagenNachruesten(); await vorlagenNachruesten();
      const nachher = vorlageFuer('Pflanze').ueberschriften.map(u => u.titel);
      // Wer sie danach selbst entfernt, bekommt sie nicht wieder
      const ohne = { ...vorlageFuer('Pflanze'), ueberschriften: vorlageFuer('Pflanze').ueberschriften.filter(u => !/nachbarn$/i.test(u.titel)) };
      await db.setzen('vorlagen', ohne); zustand.vorlagen.set(ohne.id, ohne);
      await vorlagenNachruesten();
      return { gute: nachher.filter(t => t === 'Gute Nachbarn').length, danach: vorlageFuer('Pflanze').ueberschriften.some(u => u.titel === 'Gute Nachbarn') }; }""")
    assert r == {"gute": 1, "danach": False}


def test_ebenen_wie_in_der_vorlage(geraet):
    """Notion-Seite mit leerer Oberüberschrift auf gleicher Ebene wie ihre gedachten Kinder."""
    a = geraet("Ada")
    text = "## Aussehen\nbraun\n### Hut\nrund\n## Lebensraum\n## Klima\nmild\n### Im Ökosystem\nzersetzt Holz\n### Mein Zusatz\nnotiert\n## Quellen\nBuch"
    sid = seite_per_js(a.page, "Pilz", "Pleurotus testus")
    a.page.evaluate("async ([id, t]) => { await seiteAendern(id, n => { n.text = t; }); }", [sid, text])
    a.page.evaluate("id => seiteOeffnen(id)", sid)
    expect(a.page.locator("#seite-inhalt li", has_text="Lebensraum")).to_have_count(0)
    a.page.click("#seite-bearbeiten")
    # Klima ist vorhanden, also nicht als fehlend angeboten – nur Stiel usw.
    expect(a.page.locator(".abschnitt-werkzeug .chip", has_text="Klima")).to_have_count(0)
    expect(a.page.locator(".abschnitt-werkzeug .chip", has_text="Stiel")).to_have_count(1)
    expect(a.page.locator("#ebenen-hinweis")).to_contain_text("„Klima“ als Unterabschnitt")
    a.page.click("#ebenen-angleichen")
    expect(a.page.locator("#ebenen-angleichen")).to_have_count(0)
    neu = a.page.evaluate("id => zustand.seiten.get(id).text", sid)
    assert [z for z in neu.split("\n") if z.startswith("#")] == [
        "# Aussehen", "## Hut", "# Lebensraum", "## Klima", "## Im Ökosystem", "### Mein Zusatz", "# Quellen"]
    # Fehlende Vorlage-Überschrift landet an ihrem Platz: Stiel nach Hut, Kultursubstrat hinter Im Ökosystem samt Zusatz
    a.page.locator(".abschnitt-werkzeug .chip", has_text="Stiel").click()
    a.page.locator(".abschnitt-werkzeug .chip", has_text="Kultursubstrat").click()
    expect(a.page.locator(".abschnitt-werkzeug .chip", has_text="Kultursubstrat")).to_have_count(0)
    neu = a.page.evaluate("id => zustand.seiten.get(id).text", sid)
    assert [z for z in neu.split("\n") if z.startswith("#")][:8] == [
        "# Aussehen", "## Hut", "## Stiel", "# Lebensraum", "## Klima", "## Im Ökosystem", "### Mein Zusatz", "## Kultursubstrat"]
    a.page.evaluate("id => { tafel.stapel.length = 0; seiteOeffnen(id); }", sid)
    expect(a.page.locator("#seite-inhalt li", has_text="Lebensraum")).to_have_count(1)


def bilder_an_seite(page, sid, groessen):
    """Einfarbige PNGs in gegebener Größe an eine Seite hängen, mit Vorschau wie beim Hochladen."""
    return page.evaluate("""async ([id, groessen]) => {
      const out = [];
      for (const [w, hh] of groessen) {
        const c = document.createElement('canvas'); c.width = w; c.height = hh;
        const x = c.getContext('2d'); x.fillStyle = '#c33'; x.fillRect(0, 0, w, hh);
        const blob = await new Promise(r => c.toBlob(r, 'image/png'));
        const vorschau = await bildSkalieren(blob, 360, 0.72);
        const m = { id: neueId(), eintragId: id, typ: 'foto', mime: 'image/png', name: '', blob, vorschau };
        await db.setzen('medien', m); out.push(m.id);
        await seiteAendern(id, n => { n.medien = [...(n.medien || []), { id: m.id, typ: 'foto', mime: 'image/png', bytes: blob.size, datum: '2026-05-03T10:00:00+02:00' }]; });
      }
      return out; }""", [sid, [list(g) for g in groessen]])


def test_vollbild_zoom_und_blaettern(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_per_js(p, "Pflanze", "Salvia testus")
    bilder_an_seite(p, sid, [(1200, 800), (600, 1400)])
    p.evaluate("id => seiteOeffnen(id)", sid)
    p.locator(".seite-fotos img.vb-ziel").first.click()
    vb = p.locator("#vollbild")
    expect(vb).to_be_visible()
    expect(p.locator(".vb-zahl")).to_have_text("1 / 2")  # Titelbild und Foto sind dasselbe Bild
    expect(vb).not_to_have_class(re.compile("laedt"))
    assert p.evaluate("document.querySelector('.vb-bild').naturalWidth") == 1200  # Original, nicht die Vorschau
    # Zoomen: Knopf, Mausrad, Doppeltipp
    p.click("#vb-groesser")
    assert float(vb.get_attribute("data-zoom")) > 1.5
    p.keyboard.press("0")
    expect(vb).to_have_attribute("data-zoom", "1.00")
    box = p.locator(".vb-buehne").bounding_box()
    p.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
    p.mouse.wheel(0, -300)
    expect(vb).not_to_have_attribute("data-zoom", "1.00")
    assert float(vb.get_attribute("data-zoom")) > 1.5
    p.keyboard.press("0")
    p.locator(".vb-bild").dblclick()
    expect(vb).to_have_attribute("data-zoom", "2.50")
    p.locator(".vb-bild").dblclick()
    expect(vb).to_have_attribute("data-zoom", "1.00")
    # Blättern
    p.keyboard.press("ArrowRight")
    expect(p.locator(".vb-zahl")).to_have_text("2 / 2")
    expect(p.locator("#vb-nach")).to_be_disabled()
    expect(p.locator(".vb-unter")).to_contain_text("2026")
    # Escape schließt nur das Vollbild
    p.keyboard.press("Escape")
    expect(vb).to_have_count(0)
    expect(p.locator("#tafel")).to_be_visible()
    # Die Zurück-Taste ebenso
    p.locator(".seite-fotos img.vb-ziel").nth(1).click()
    expect(p.locator(".vb-zahl")).to_have_text("2 / 2")
    p.go_back()
    expect(vb).to_have_count(0)
    expect(p.locator("#tafel")).to_be_visible()
    # Fotos im Text öffnen ebenfalls das Vollbild
    mid = p.evaluate("id => zustand.seiten.get(id).medien[1].id", sid)
    p.evaluate("async ([id, mid]) => { await seiteAendern(id, n => { n.text = `# Aussehen\\n![Blatt](medien/${mid})`; }); tafelNeu(); }", [sid, mid])
    p.locator("img.md-bild").click()
    expect(p.locator("#vollbild .vb-bild")).to_have_attribute("alt", "Blatt")
    p.click("#vb-zu")
    expect(vb).to_have_count(0)


def test_orte_nach_bereich(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    topf = ort_per_js(p, "Hochbeet")
    kind = ort_per_js(p, "Kübel am Zaun", in_id=topf, koord=None)
    wald = ort_per_js(p, "Waldrand")
    ort_per_js(p, "Fensterbank", lage="drinnen")
    p.click("#reiter-orte")
    offen = p.locator('#b-orte [data-bereich="offen"]')
    expect(offen).to_contain_text("Kübel am Zaun")
    expect(offen).to_contain_text("Waldrand")
    expect(p.locator('#b-orte [data-bereich="drinnen"]')).to_contain_text("Fensterbank")
    expect(p.locator(f'[data-ort-offen="{kind}"] .chip')).to_have_count(0)  # Unterorte erben
    p.locator(f'[data-ort-offen="{wald}"] [data-setze-bereich="auswaerts"]').click()
    expect(p.locator('#b-orte [data-bereich="auswaerts"]')).to_contain_text("Waldrand")
    expect(p.locator("#orte-alle-garten")).to_have_text("Alle 1 zum eigenen Garten")
    p.click("#orte-alle-garten")
    expect(offen).to_have_count(0)
    garten = p.locator('#b-orte [data-bereich="eigen"]')
    expect(garten).to_contain_text("Kübel am Zaun")
    assert p.evaluate(f"zustand.seiten.get('{kind}').bereich") is None
    assert p.evaluate(f"tagsOrt(zustand.seiten.get('{kind}')).has('eigener-garten')")
    assert p.evaluate(f"tagsOrt(zustand.seiten.get('{wald}')).has('auswaerts')")
    p.evaluate(f"seiteOeffnen('{kind}')")
    expect(p.locator("#ort-bereich")).to_have_text("BereichEigener Garten (vom übergeordneten Ort)")
    tafel_schliessen(p)
    # Neuer Ort: Bereich wählbar, der zuletzt gewählte ist vorbelegt
    p.click("#neu")
    p.click("#neu-ort")
    p.fill("#no-titel", "Teich im Park")
    p.select_option("#no-bereich", "auswaerts")
    p.click("#no-anlegen")
    expect(p.locator("#ort-bereich")).to_contain_text("Auswärts")
    tafel_schliessen(p)
    p.click("#neu")
    p.click("#neu-ort")
    expect(p.locator("#no-bereich")).to_have_value("auswaerts")
    tafel_schliessen(p)
    # Bereich reist im Archiv mit
    pfad = archiv_speichern(p, tmp_path / "bereich.zip")
    b = geraet("Mira")
    archiv_laden(b.page, pfad)
    b.page.click("#reiter-orte")
    expect(b.page.locator('#b-orte [data-bereich="auswaerts"]')).to_contain_text("Teich im Park")
    expect(b.page.locator('#b-orte [data-bereich="eigen"]')).to_contain_text("Kübel am Zaun")


def test_lageplan_im_eigenen_garten(geraet, tmp_path):
    from PIL import Image
    a = geraet("Ada")
    p = a.page
    topf = ort_per_js(p, "Kräuterkasten")
    p.evaluate(f"bereichSetzen(['{topf}'], 'eigen')")
    eintrag_am_ort(p, "Knospen", topf, foto=True)
    plan = tmp_path / "plan.png"
    Image.new("RGB", (3000, 2000), "white").save(plan)
    plan2 = tmp_path / "plan2.png"
    Image.new("RGB", (1600, 1000), "white").save(plan2)
    p.click("#reiter-orte")
    p.click("#lageplan-neu")
    expect(p.locator("#lp-ort")).to_have_value("__neu")
    p.set_input_files("#lp-datei", str(plan))
    expect(p.locator(".seite-titel")).to_have_text("Eigener Garten")
    expect(p.locator("#ort-lageplan img")).to_be_visible()
    garten = "zustand.seiten.get('ort-eigener-garten')"
    assert p.evaluate(f"{garten}.bereich") == "eigen"
    # Volle Auflösung, nicht in Fotoreihe und Fotoleiste, nicht automatisch Titelbild
    groesse = p.evaluate(f"""async () => {{ const m = planFotos({garten})[0]; const g = await db.holen('medien', m.id);
      const b = await createImageBitmap(g.blob); return [b.width, b.height]; }}""")
    assert groesse == [3000, 2000]
    expect(p.locator("#ort-fotoreihe")).to_have_count(0)
    expect(p.locator(".seite-fotos .medium")).to_have_count(0)
    expect(p.locator("#seite-banner")).to_have_count(0)
    tafel_schliessen(p)
    # Startseite: Plan oben im eigenen Garten, antippen = Vollbild
    p.locator("#lageplan-start img").click()
    expect(p.locator("#vollbild .vb-unter")).to_contain_text("Lageplan · Eigener Garten · Stand")
    expect(p.locator("#vollbild")).not_to_have_class(re.compile("laedt"))
    assert p.evaluate("document.querySelector('.vb-bild').naturalWidth") == 3000
    p.keyboard.press("Escape")
    # Jeder Ort im Garten führt zum Plan
    p.evaluate(f"seiteOeffnen('{topf}')")
    p.click("#ort-lageplan-zeigen")
    expect(p.locator("#vollbild .vb-unter")).to_contain_text("Eigener Garten")
    p.keyboard.press("Escape")
    # Fotoreihe: Vollbild, von dort zur Beobachtung
    p.locator("#ort-fotoreihe img").click()
    p.click("#vb-aktion")
    expect(p.locator("#vollbild")).to_have_count(0)
    expect(p.locator("#editor")).to_be_visible()
    expect(p.locator("#f-beob")).to_have_value("Knospen")
    p.keyboard.press("Escape")
    expect(p.locator("#editor")).to_be_hidden()
    # Ein neuer Plan ersetzt den alten; der frühere bleibt mit Datum
    p.evaluate("seiteOeffnen('ort-eigener-garten')")
    p.click("#seite-bearbeiten")
    p.set_input_files("#plan-eingabe", str(plan2))
    expect(p.locator(".lageplan-frueher .chip")).to_have_count(1)
    assert p.evaluate(f"planFotos({garten}).length") == 2
    tafel_schliessen(p)
    pfad = archiv_speichern(p, tmp_path / "plan.zip")
    b = geraet("Mira")
    archiv_laden(b.page, pfad)
    assert b.page.evaluate(f"planFotos({garten}).length") == 2
    b.page.click("#reiter-orte")
    expect(b.page.locator("#lageplan-start img")).to_be_visible()


def test_lageplan_auf_der_startseite_ersetzen_entfernen_und_svg(geraet, tmp_path):
    from PIL import Image
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Hochbeet")
    p.evaluate(f"bereichSetzen(['{ort}'], 'eigen')")
    plan = tmp_path / "plan.png"
    Image.new("RGB", (900, 900), "white").save(plan)
    svg = tmp_path / "plan.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">'
                   '<rect width="1200" height="800" fill="#eee"/><text x="300" y="300" font-size="40">1</text></svg>')
    leer = tmp_path / "leer.png"
    leer.write_bytes(b"")
    garten = "ortVon('ort-eigener-garten')"
    p.click("#reiter-orte")
    p.click("#lageplan-neu")
    p.set_input_files("#lp-datei", str(plan))
    expect(p.locator(".seite-titel")).to_have_text("Eigener Garten")
    tafel_schliessen(p)
    # Dieselbe Datei noch einmal über die Startseite: wird ein neuer Plan
    p.set_input_files("#lp-start-datei", str(plan))
    expect(p.locator("#toast")).to_contain_text("Neuer Lageplan eingesetzt")
    assert p.evaluate(f"planFotos({garten}).length") == 2
    # Entfernen direkt auf der Startseite, mit Nachfrage
    p.click("#lp-start-weg")
    expect(p.locator("#lp-start-weg")).to_have_text("Wirklich entfernen?")
    p.click("#lp-start-weg")
    expect(p.locator("#toast")).to_contain_text("jetzt gilt der vorige")
    p.click("#lp-start-weg")
    p.click("#lp-start-weg")
    expect(p.locator("#lageplan-neu")).to_be_visible()
    assert p.evaluate(f"planFotos({garten}).length") == 0
    # Danach wieder einsetzen (so ging es auf dem Handy nicht weiter)
    p.click("#lageplan-neu")
    expect(p.locator("#lp-ort")).to_have_value("ort-eigener-garten")
    p.set_input_files("#lp-datei", str(plan))
    expect(p.locator(".seite-titel")).to_have_text("Eigener Garten")
    expect(p.locator("#ort-lageplan img")).to_be_visible()
    tafel_schliessen(p)
    # Leere Datei: sichtbare Meldung statt stillem Abbruch
    p.set_input_files("#lp-start-datei", str(leer))
    expect(p.locator("#toast")).to_contain_text("ließ sich nicht einsetzen")
    # SVG: bleibt Vektor und lässt sich weit vergrößern
    p.set_input_files("#lp-start-datei", str(svg))
    expect(p.locator("#toast")).to_contain_text("Neuer Lageplan eingesetzt")
    assert p.evaluate(f"planFotos({garten})[0].mime") == "image/svg+xml"
    p.locator("#lageplan-start img").click()
    expect(p.locator("#vollbild")).not_to_have_class(re.compile("laedt"))
    assert p.evaluate("document.querySelector('.vb-bild').naturalWidth") == 1200
    for _ in range(6):
        p.click("#vb-groesser")
    expect(p.locator("#vollbild")).to_have_attribute("data-zoom", "10.00")


def test_ortsgruppen_einklappen_und_mehrere_orte_anlegen(geraet):
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Hochbeet")
    p.evaluate(f"bereichSetzen(['{ort}'], 'eigen')")
    p.click("#reiter-orte")
    gruppe = p.locator('#b-orte details[data-bereich="eigen"]')
    expect(gruppe).to_have_attribute("open", "")
    gruppe.locator("summary").click()
    expect(gruppe).not_to_have_attribute("open", "")
    p.reload()
    p.click("#reiter-orte")
    expect(p.locator('#b-orte details[data-bereich="eigen"]')).not_to_have_attribute("open", "")
    # Mehrere auf einmal
    p.click("#neu")
    p.click("#neu-ort")
    p.click("#no-mehrere")
    expect(p.locator("#no-titel")).to_be_hidden()
    p.fill("#no-namen", "Kübel 16\nKübel 17\nKübel 17\nhochbeet\n")
    p.select_option("#no-bereich", "eigen")
    p.click("#no-anlegen")
    expect(p.locator("#toast")).to_have_text("2 Orte angelegt, 1 gab es schon.")
    expect(p.locator("#tafel")).to_be_hidden()
    neu = p.evaluate("sichtbareOrte().filter(o => o.titel.startsWith('Kübel')).map(o => [o.titel, o.bereich, o.koordinaten])")
    assert neu == [["Kübel 16", "eigen", None], ["Kübel 17", "eigen", None]]


def test_pilzvorlage_gehoelze_filter_und_hinweise(geraet):
    a = geraet("Ada")
    p = a.page
    # Neue Geräte haben die Liste gleich; ältere Vorlagen bekommen sie einmal, ohne neueren Zeitstempel
    assert "Buche" in p.evaluate("vorlageFuer('Pilz').listen.find(l => l.name === 'Gehölze').werte")
    r = p.evaluate("""async () => {
      const v = vorlageFuer('Pilz'); const alt = { ...v, listen: [] };
      await db.setzen('vorlagen', alt); zustand.vorlagen.set(alt.id, alt);
      await einstellungSetzen('anpassungen', ['pflanze-nachbarn']);
      await vorlagenNachruesten(); await vorlagenNachruesten();
      const n = vorlageFuer('Pilz');
      return [n.listen.filter(l => l.name === 'Gehölze').length, n.geaendert === v.geaendert]; }""")
    assert r == [1, True]
    # Erkennen im Text: gebeugt und als Wortanfang, aber nicht in fremden Wörtern
    faelle = [["unter Erlen am Bach", "Erle", True], ["ein Erlebnis", "Erle", False], ["in Kiefernwäldern", "Kiefer", True],
              ["zum Lindern", "Linde", False], ["laut Buch", "Buche", False], ["auf Buchenholz", "Buche", True]]
    assert p.evaluate("f => f.map(([t, w]) => imTextErwaehnt(t, w))", faelle) == [x[2] for x in faelle]
    # Drei Pilze an verschiedenen Gehölzen
    ids = {}
    for titel, baum in [("Fungus alpha", "Buche"), ("Fungus beta", "Eiche"), ("Fungus gamma", "Kiefer")]:
        ids[titel] = seite_per_js(p, "Pilz", titel)
        p.evaluate("async ([id, b]) => { await seiteAendern(id, n => { n.listen = [{ name: 'Gehölze', werte: [b] }]; }); }", [ids[titel], baum])
    seite_per_js(p, "Pilz", "Fungus delta")
    # Werte derselben Liste: ODER; zusammen mit der Gruppe: UND
    treffer = p.evaluate("""() => { zustand.filter.tags = new Set(['gehölze:buche', 'gehölze:eiche', 'pilz']);
      const t = startSeitenGefiltert().map(s => s.titel); zustand.filter.tags = new Set(); return t; }""")
    assert treffer == ["Fungus alpha", "Fungus beta"]
    # Pflegen kennt Pilze ohne Gehölze
    assert p.evaluate("sichtbareSeiten().filter(LUECKEN.find(l => l.id === 'gehoelze').passt).map(s => s.titel)") == ["Fungus delta"]
    # Kopf bearbeiten: im Text erwähnte Gehölze sind markiert, gewählt wird nur per Tipp
    gid = ids["Fungus gamma"]
    p.evaluate("async id => { await seiteAendern(id, n => { n.text = '# Lebensraum\\nAn Buchenholz, selten unter Kiefern.'; }); seiteOeffnen(id); }", gid)
    p.click("#seite-bearbeiten")
    p.click("#kopf-bearbeiten")
    liste = p.locator('[data-liste="Gehölze"]')
    expect(liste.locator(".liste-erwaehnt")).to_contain_text("Buche")
    expect(liste.locator('.chip-erwaehnt[data-wert="Buche"]')).to_have_attribute("aria-pressed", "false")
    expect(liste.locator('.chip-erwaehnt[data-wert="Kiefer"]')).to_have_count(0)  # schon gewählt
    liste.locator('[data-wert="Buche"]').click()
    expect(liste.locator('[data-wert="Buche"]')).to_have_attribute("aria-pressed", "true")
    p.click("#kopf-speichern")
    expect(p.locator("#kopf-formular")).to_have_count(0)
    p.wait_for_function("id => zustand.seiten.get(id).listen.find(l => l.name === 'Gehölze').werte.length === 2", arg=gid)
    werte = p.evaluate("id => zustand.seiten.get(id).listen.find(l => l.name === 'Gehölze').werte", gid)
    assert sorted(werte) == ["Buche", "Kiefer"]


def test_arten_am_ort_bearbeiten_und_bestand(geraet, tmp_path):
    a = geraet("Ada")
    p = a.page
    art_a = seite_per_js(p, "Pflanze", "Salvia alpha", "Salbei A")
    art_b = seite_per_js(p, "Pflanze", "Salvia beta", "Salbei B")
    art_c = seite_per_js(p, "Pflanze", "Salvia gamma", "Salbei C")
    ort = ort_per_js(p, "Kübel am Zaun")
    p.evaluate("async id => { await seiteAendern(id, n => { n.text = '# Bepflanzung und Bewohner\\n[[Salvia alpha]]'; }); }", ort)
    eintrag_am_ort(p, "", ort, arten=[art_b], markierung=True, zeitpunkt="2026-06-01T10:00:00+02:00")
    p.evaluate(f"seiteOeffnen('{ort}')")
    arten = p.locator("#ort-arten .ort-arten")
    expect(arten).to_contain_text("Salvia alpha")
    expect(arten).to_contain_text("Salvia beta")
    # Eine Art ist weg, eine neue dazugekommen
    p.click("#ort-arten-bearbeiten")
    p.locator(f'.bestand-zeile[data-art="{art_a}"] input').uncheck()
    p.click("#bestand-art-dazu")
    p.fill("#artwahl-suche", "gamma")
    p.locator(".art-zeile", has_text="Salvia gamma").click()
    expect(p.locator(f'.bestand-zeile[data-art="{art_c}"] input')).to_be_checked()
    p.click("#bestand-speichern")
    expect(p.locator("#toast")).to_have_text("1 da, 1 nicht mehr da.")
    expect(p.locator("#ort-arten")).to_be_visible()
    expect(arten).not_to_contain_text("Salvia alpha")
    expect(arten).to_contain_text("Salvia gamma")
    expect(p.locator("#ort-frueher")).to_contain_text("Salvia alpha (steht noch im Text)")
    e = p.evaluate(f"sichtbare().find(e => e.ort_seite === '{ort}' && e.nicht_mehr)")
    assert e["arten"] == [art_c] and e["nicht_mehr"] == [art_a] and e["markierung"] is True and "bestand" not in e
    # Zeitleiste zeigt die Änderung
    expect(p.locator(".nicht-mehr").first).to_contain_text("Salvia alpha")
    # Bestand aufnehmen: alle angehakten jetzt gesehen, die frühere ist wieder da
    p.click("#ort-arten-bearbeiten")
    expect(p.locator(f'.bestand-zeile[data-art="{art_a}"]')).to_contain_text("nicht mehr da seit")
    p.locator(f'.bestand-zeile[data-art="{art_a}"] input').check()
    p.check("#bestand-gesehen")
    p.fill("#bestand-notiz", "Im Winter nur Rosetten.")
    p.click("#bestand-speichern")
    p.wait_for_function(f"sichtbare().some(e => e.ort_seite === '{ort}' && e.bestand)")
    expect(p.locator("#ort-arten")).to_be_visible()
    expect(p.locator("#ort-frueher")).to_have_count(0)
    b2 = p.evaluate(f"sichtbare().find(e => e.ort_seite === '{ort}' && e.bestand)")
    assert sorted(b2["arten"]) == sorted([art_a, art_b, art_c]) and b2["beobachtung"] == "Im Winter nur Rosetten." and "markierung" not in b2
    # Archiv: nicht mehr da reist mit
    tafel_schliessen(p)
    pfad = archiv_speichern(p, tmp_path / "bestand.zip")
    b = geraet("Mira")
    archiv_laden(b.page, pfad)
    stand = b.page.evaluate(f"(() => {{ const s = artenStandAmOrt(zustand.seiten.get('{ort}')); return [s.aktuell.length, s.frueher.length]; }})()")
    assert stand == [3, 0]
    assert b.page.evaluate(f"sichtbare().filter(e => e.ort_seite === '{ort}' && (e.nicht_mehr || []).length).length") == 1
    assert b.page.evaluate("sichtbare().some(e => 'nicht_mehr_namen' in e)") is False


def test_listenwerte_fuehren_zur_seite_und_zurueck(geraet):
    a = geraet("Ada")
    p = a.page
    buche = seite_per_js(p, "Pflanze", "Fagus sylvatica", "Rotbuche, Buche")
    seite_per_js(p, "Pflanze", "Carpinus betulus", "Hainbuche")
    pilz = seite_per_js(p, "Pilz", "Fungus alpha")
    p.evaluate("async id => { await seiteAendern(id, n => { n.listen = [{ name: 'Gehölze', werte: ['Buche', 'Eiche'] }]; }); seiteOeffnen(id); }", pilz)
    expect(p.locator('#seite-listen a[data-wert="Buche"]')).to_be_visible()
    expect(p.locator('#seite-listen a[data-wert="Eiche"]')).to_have_count(0)  # keine Seite dazu
    p.locator('#seite-listen a[data-wert="Buche"]').click()
    expect(p.locator(".seite-titel")).to_have_text("Fagus sylvatica")
    expect(p.locator('[data-liste-verweis="Gehölze"]')).to_contain_text("Fungus alpha")
    p.locator('[data-liste-verweis="Gehölze"] a').click()
    expect(p.locator(".seite-titel")).to_have_text("Fungus alpha")
    # Hainbuche ist nicht Buche
    assert p.evaluate("seiteFuerWert('Buche').titel") == "Fagus sylvatica"
    assert p.evaluate(f"listenVerweiseAuf(zustand.seiten.get('{buche}')).size") == 1


def test_bestand_in_derselben_sekunde_bleibt_in_reihenfolge(geraet):
    a = geraet("Ada")
    p = a.page
    art = seite_per_js(p, "Pflanze", "Salvia alpha", "Salbei A")
    ort = ort_per_js(p, "Kübel am Zaun")
    r = p.evaluate("""async ([o, art]) => {
      const ort = zustand.seiten.get(o);
      await bestandSpeichern(ort, { da: [art] });
      await bestandSpeichern(ort, { weg: [art] });
      await bestandSpeichern(ort, { da: [art] });
      const s = artenStandAmOrt(ort); return [s.aktuell.length, s.frueher.length]; }""", [ort, art])
    assert r == [1, 0]


TEXT_PILZ = "# Aussehen\nbraun\n# Lebensraum\nauf Holz\n# Mögliche Verwechslungen\nÄhnlich dem Testling, aber mit Ring."


def test_rueckgaengig_abschnitt_und_mehrere_schritte(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_per_js(p, "Pilz", "Fungus alpha")
    p.evaluate("async ([id, t]) => { await seiteAendern(id, n => { n.text = t; }, { ohneRueckgaengig: true }); seiteOeffnen(id); }", [sid, TEXT_PILZ])
    expect(p.locator("#rueckgaengig-leiste")).to_have_count(0)
    p.click("#seite-bearbeiten")
    # Versehentlich entfernt – gleich zurück über die Meldung
    p.locator('button[data-abschnitt="Mögliche Verwechslungen"]').first.click()
    entfernen = p.get_by_role("button", name="Abschnitt entfernen")
    entfernen.click()
    p.get_by_role("button", name="Wirklich entfernen?").click()
    expect(p.locator("#toast")).to_contain_text("Abschnitt „Mögliche Verwechslungen“ entfernt.")
    expect(p.locator("#rueckgaengig-leiste")).to_contain_text("Abschnitt „Mögliche Verwechslungen“ entfernt")
    p.click("#toast-aktion")
    expect(p.locator("#toast")).to_contain_text("Rückgängig: Abschnitt „Mögliche Verwechslungen“ entfernt.")
    assert p.evaluate("id => zustand.seiten.get(id).text", sid) == TEXT_PILZ
    expect(p.locator("#rueckgaengig-leiste")).to_have_count(0)
    # Zwei Änderungen, zweimal zurück – über die Leiste oben auf der Seite
    abschnitt_schreiben(p, "Aussehen", "hellbraun")
    abschnitt_schreiben(p, "Lebensraum", "auf Laubholz")
    expect(p.locator("#rueckgaengig-leiste")).to_contain_text("„Lebensraum“ geändert")
    p.click("#seite-rueckgaengig")
    expect(p.locator("#rueckgaengig-leiste")).to_contain_text("„Aussehen“ geändert")
    p.click("#seite-rueckgaengig")
    expect(p.locator("#rueckgaengig-leiste")).to_have_count(0)
    assert p.evaluate("id => zustand.seiten.get(id).text", sid) == TEXT_PILZ
    # Was rückgängig gemacht wurde, steht im Verlauf
    assert p.evaluate("id => zustand.seiten.get(id).verlauf.some(f => f.inhalt.text.includes('auf Laubholz'))", sid)
    # Ist die Seite inzwischen anders geändert worden (etwa durch ein Archiv), wird nichts überschrieben
    abschnitt_schreiben(p, "Aussehen", "dunkel")
    p.evaluate("async id => { const s = zustand.seiten.get(id); await seiteSpeichernRoh({ ...s, text: s.text + '\\nvom anderen Gerät', fassung: neueId() }); tafelNeu(); }", sid)
    p.click("#seite-rueckgaengig")
    expect(p.locator("#toast")).to_contain_text("inzwischen anders geändert")
    assert "vom anderen Gerät" in p.evaluate("id => zustand.seiten.get(id).text", sid)


def test_verlauf_einzelnen_abschnitt_zurueckholen(geraet):
    a = geraet("Ada")
    p = a.page
    sid = seite_per_js(p, "Pilz", "Fungus beta")
    p.evaluate("async ([id, t]) => { await seiteAendern(id, n => { n.text = t; }, { ohneRueckgaengig: true }); }", [sid, TEXT_PILZ])
    # Später, in einer anderen Sitzung: Abschnitt fehlt, anderes wurde weiter bearbeitet
    p.evaluate("""async id => {
      await seiteAendern(id, n => { const t = abschnitteAus(n.text); t.abschnitte.splice(2, 1); t.abschnitte[0].inhalt = 'hellbraun, neu beschrieben'; n.text = textAus(t); },
        { immerSichern: true, ohneRueckgaengig: true });
      seiteOeffnen(id); }""", sid)
    p.locator(".verlauf summary").click()
    p.locator(".verlauf li button").first.click()
    zeile = p.locator('.zurueck-zeile[data-zurueck="Mögliche Verwechslungen"]')
    expect(zeile).to_contain_text("fehlt jetzt")
    expect(p.locator('.zurueck-zeile[data-zurueck="Aussehen"]')).to_contain_text("steht jetzt anders da")
    zeile.get_by_role("button", name="Zurückholen").click()
    expect(p.locator("#toast")).to_contain_text("„Mögliche Verwechslungen“ zurückgeholt.")
    teile = p.evaluate("id => abschnitteAus(zustand.seiten.get(id).text).abschnitte.map(a => [a.titel, a.inhalt.trim()])", sid)
    assert teile == [["Aussehen", "hellbraun, neu beschrieben"], ["Lebensraum", "auf Holz"], ["Mögliche Verwechslungen", "Ähnlich dem Testling, aber mit Ring."]]


def test_eintrag_und_seite_loeschen_rueckgaengig(geraet):
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Kübel am Zaun")
    eintrag_am_ort(p, "Knospen", ort, foto=True)
    eid = p.evaluate("sichtbare()[0].id")
    p.evaluate("id => editorOeffnen(id)", eid)
    p.click("#eintrag-loeschen")
    p.click("#eintrag-loeschen")
    expect(p.locator("#toast")).to_contain_text("Eintrag gelöscht.")
    assert p.evaluate("id => !!zustand.eintraege.get(id).geloescht", eid)
    p.click("#toast-aktion")
    expect(p.locator("#toast")).to_have_text("Eintrag wiederhergestellt.")
    e = p.evaluate("id => zustand.eintraege.get(id)", eid)
    assert e["beobachtung"] == "Knospen" and not e.get("geloescht")
    assert p.evaluate("async id => !!(await db.holen('medien', zustand.eintraege.get(id).medien[0].id))", eid)
    # Seite löschen und zurückholen, samt Foto
    sid = seite_per_js(p, "Pilz", "Fungus gamma")
    bilder_an_seite(p, sid, [(300, 200)])
    p.evaluate("id => seiteOeffnen(id)", sid)
    p.click("#seite-bearbeiten")
    p.click("#seite-loeschen")
    p.click("#seite-loeschen")
    expect(p.locator("#toast")).to_contain_text("Seite gelöscht.")
    p.click("#toast-aktion")
    expect(p.locator("#toast")).to_have_text("Seite wiederhergestellt.")
    expect(p.locator(".seite-titel")).to_have_text("Fungus gamma")
    s = p.evaluate("id => zustand.seiten.get(id)", sid)
    assert not s.get("geloescht") and len(s["medien"]) == 1
    assert p.evaluate("async id => !!(await db.holen('medien', zustand.seiten.get(id).medien[0].id))", sid)


def test_reiter_unten_und_verteilte_startseite(geraet):
    a = geraet("Ada")
    p = a.page
    reiter = p.locator(".reiter button")
    expect(reiter).to_have_text(["Start", "Orte", "Karte", "Gelesen", "Logbuch"])
    box = p.locator(".reiter").bounding_box()
    assert box["y"] + box["height"] >= 855  # unten am Bildschirmrand
    expect(p.locator("#reiter-jahr")).to_have_count(0)
    # Start: Monat, laufende Projekte, zuletzt beobachtet, Statistik (zu)
    expect(p.locator("#ansicht-start > details")).to_have_count(4)
    expect(p.locator("#b-statistik")).not_to_have_attribute("open", "")
    for i in range(5):
        eintrag_per_js(p, f"Notiz {i}")
    expect(p.locator("#b-letzte-inhalt .eintrag")).to_have_count(3)
    expect(p.locator("#letzte-alle")).to_have_text("Alle im Logbuch (5)")
    p.click("#letzte-alle")
    expect(p.locator("#reiter-logbuch")).to_have_attribute("aria-selected", "true")
    expect(p.locator("#liste .eintrag")).to_have_count(5)
    # Statistik beim Aufklappen
    p.click("#reiter-start")
    p.locator("#b-statistik > summary").click()
    expect(p.locator('[data-stat="beobachtungen"] .stat-zahl')).to_have_text("5")
    expect(p.locator(".stat-monate .balken")).to_have_count(12)
    # Orte als eigener Reiter, Filter bleibt dort
    ort_per_js(p, "Hochbeet")
    p.click("#reiter-orte")
    expect(p.locator("#ansicht-orte")).to_contain_text("Hochbeet")
    expect(p.locator("#filter")).to_be_visible()
    p.click("#reiter-gelesen")
    expect(p.locator("#filter")).to_be_hidden()


def test_frueher_im_monat_beobachtet(geraet):
    a = geraet("Ada")
    p = a.page
    import datetime
    heute = datetime.date.today()
    vor_einem_jahr = f"{heute.year - 1}-{heute.month:02d}-10T09:00:00+01:00"
    eintrag_per_js(p, "Heute gesehen")
    p.evaluate("""z => { const e = { id: neueId(), erstellt: z, geaendert: z, zeitpunkt: z, ort: null, beobachtung: 'Vor einem Jahr gesehen', deutung: '', tags: [], medien: [] };
      return db.setzen('eintraege', e).then(() => { zustand.eintraege.set(e.id, e); allesZeichnen(); }); }""", vor_einem_jahr)
    expect(p.locator("#b-frueher-zahl")).to_have_text("1")
    p.locator("#b-frueher > summary").click()
    expect(p.locator("#b-frueher-inhalt")).to_contain_text(f"{heute.year - 1} (1)")
    expect(p.locator("#b-frueher-inhalt")).to_contain_text("Vor einem Jahr gesehen")
    expect(p.locator("#b-frueher-inhalt")).not_to_contain_text("Heute gesehen")


def test_gelesen_nach_gruppen_mit_pflegen_und_listen_tags(geraet):
    a = geraet("Ada")
    p = a.page
    seite_mit_feldern(p, "Pflanze", "Calendula officinalis", [("Familie", "Asteraceae")])
    pilz = seite_per_js(p, "Pilz", "Fungus alpha")
    p.evaluate("async id => { await seiteAendern(id, n => { n.listen = [{ name: 'Gehölze', werte: ['Buche'] }]; }); }", pilz)
    tafel_schliessen(p)
    p.click("#reiter-gelesen")
    expect(p.locator("#g-liste > details.gruppe-bereich")).to_have_count(2)
    expect(p.locator("#g-pflegen")).not_to_have_attribute("open", "")
    # Tags aus Auswahllisten über die Vorschläge der Suche
    p.fill("#g-suche", "gehölze:bu")
    p.locator("#g-suche-vorschlaege .vorschlag", has_text="#gehölze:buche").click()
    expect(p.locator("#g-tags")).to_contain_text("#gehölze:buche")
    expect(p.locator("#g-liste .seite-karte")).to_have_count(1)
    expect(p.locator("#g-liste")).to_contain_text("Fungus alpha")
    p.locator("#g-tags .chip").click()
    expect(p.locator("#g-liste > details.gruppe-bereich")).to_have_count(2)
    # Pflegen klappt auf, wenn eine Lücke gewählt ist
    p.locator("#g-pflegen > summary").click()
    p.locator("#g-luecken .chip", has_text="Pilz ohne Gehölze").click()
    expect(p.locator("#g-liste .seite-karte")).to_have_count(0)


def test_rundgang_am_ort_foto_video_und_grosse_videos(geraet, tmp_path):
    from PIL import Image
    a = geraet("Ada")
    p = a.page
    ort = ort_per_js(p, "Kübel am Zaun")
    p.evaluate(f"seiteOeffnen('{ort}')")
    rundgang = p.locator("#ort-rundgang")
    expect(rundgang.locator(".knopf")).to_have_text(["Art markieren", "Arten abhaken", "Foto / Video", "Notiz"])
    # Die Leiste steht vor den Angaben zum Ort
    assert p.locator("#ort-rundgang").bounding_box()["y"] < p.locator("#ort-lage").bounding_box()["y"]
    bild = tmp_path / "blatt.png"
    Image.new("RGB", (80, 60), "green").save(bild)
    p.set_input_files("#ort-foto-eingabe", str(bild))
    expect(p.locator("#editor")).to_be_visible()
    expect(p.locator("#medien-liste .medium")).to_have_count(1)
    assert p.evaluate("entwurf.eintrag?.ort_seite || document.querySelector('#f-ortseite').value") == ort
    # Großes Video: erst nach Rückfrage
    p.evaluate("medienHinzufuegen([new File([new Uint8Array(51 * 1024 * 1024)], 'lang.mp4', { type: 'video/mp4' })])")
    expect(p.locator("#toast")).to_contain_text("MB groß")
    expect(p.locator("#medien-liste .medium")).to_have_count(1)
    p.click("#toast-aktion")
    expect(p.locator("#medien-liste .medium.video")).to_have_count(1)
    # Kleines Video direkt
    p.evaluate("medienHinzufuegen([new File([new Uint8Array(1024)], 'kurz.mp4', { type: 'video/mp4' })])")
    expect(p.locator("#medien-liste .medium.video")).to_have_count(2)


def test_pilzvorlage_bekommt_geruch(geraet):
    a = geraet("Ada")
    p = a.page
    titel = p.evaluate("vorlageFuer('Pilz').ueberschriften.map(u => u.titel)")
    assert titel.index("Geruch") == titel.index("Fleisch") + 1
    r = p.evaluate("""async () => {
      const v = vorlageFuer('Pilz'); const alt = { ...v, ueberschriften: v.ueberschriften.filter(u => u.titel !== 'Geruch') };
      await db.setzen('vorlagen', alt); zustand.vorlagen.set(alt.id, alt);
      await einstellungSetzen('anpassungen', ['pflanze-nachbarn', 'pilz-gehoelze']);
      await vorlagenNachruesten(); await vorlagenNachruesten();
      const n = vorlageFuer('Pilz').ueberschriften;
      return [n.filter(u => u.titel === 'Geruch').length, n[n.findIndex(u => u.titel === 'Geruch') - 1].titel, n.find(u => u.titel === 'Geruch').ebene]; }""")
    assert r == [1, "Fleisch", 2]
