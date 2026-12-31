"""Gemeinsame Vorbereitung für die Tests des Logbuchs.

Startet einen kleinen Webserver für die fertige App (dist/ oder, im Repo, den
Hauptordner) und stellt Browser-Seiten mit Standort bereit. Netzanfragen nach
außen (Schriften, Karte, Wetter) werden abgefangen, damit die Tests offline
und immer gleich laufen.

Aufruf:  pip install pytest playwright && playwright install chromium
         pytest tests/
"""
import functools
import http.server
import json
import pathlib
import threading

import pytest
from playwright.sync_api import sync_playwright

WURZEL = pathlib.Path(__file__).resolve().parent.parent
# Im Entwicklungsordner liegt die App in dist/, im GitHub-Repo direkt im Hauptordner
APP_ORDNER = WURZEL / "dist" if (WURZEL / "dist" / "index.html").exists() else WURZEL

WETTER = {"current": {"temperature_2m": 4.5, "relative_humidity_2m": 80, "precipitation": 0,
                      "cloud_cover": 90, "wind_speed_10m": 8, "weather_code": 3}}


class _StillerHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def basis_url():
    handler = functools.partial(_StillerHandler, directory=str(APP_ORDNER))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}/index.html"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


def _kontext(browser, tmp_path_factory):
    ctx = browser.new_context(
        viewport={"width": 400, "height": 860},
        accept_downloads=True,
        geolocation={"latitude": 52.5163, "longitude": 13.3777, "accuracy": 6},
        permissions=["geolocation"],
    )
    ctx.route("https://api.open-meteo.com/**", lambda r: r.fulfill(content_type="application/json", body=json.dumps(WETTER)))
    ctx.route("https://fonts.googleapis.com/**", lambda r: r.abort())
    ctx.route("https://fonts.gstatic.com/**", lambda r: r.abort())
    ctx.route("https://tile.openstreetmap.org/**", lambda r: r.abort())
    return ctx


class Geraet:
    """Ein Gerät mit eigenem, leerem Speicher (eigener Browser-Kontext)."""

    def __init__(self, browser, basis_url, name):
        self.ctx = _kontext(browser, None)
        self.page = self.ctx.new_page()
        self.fehler = []
        self.page.on("pageerror", lambda e: self.fehler.append(str(e)))
        self.page.goto(basis_url)
        self.page.wait_for_selector("#liste", state="attached")
        self.page.wait_for_timeout(300)
        if name:
            self.name_setzen(name)

    def name_setzen(self, name):
        p = self.page
        p.click("#menue-archiv")
        p.fill("#e-autor", name)
        p.press("#e-autor", "Tab")
        p.click("#reiter-liste")


@pytest.fixture
def geraet(browser, basis_url):
    erstellte = []

    def neu(name="Ada"):
        g = Geraet(browser, basis_url, name)
        erstellte.append(g)
        return g

    yield neu
    for g in erstellte:
        assert not g.fehler, f"JavaScript-Fehler: {g.fehler}"
        g.ctx.close()
