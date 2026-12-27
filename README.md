# Mobile Problemstoffsammlung Hamburg 2026 – Kartenansicht

Eine interaktive Karte der **mobilen Problemstoffsammlung** der Stadtreinigung
Hamburg für 2026. Die offiziellen Termine stehen nur in einem schwer lesbaren,
zweispaltigen PDF – diese Seite zeigt alle Standorte und Abholtermine auf einer
OpenStreetMap-Karte.

**➡️ Live: https://maxdaten.github.io/problemstoffsammlung-hamburg/**

![Screenshot](docs/screenshot.png)

## Funktionen

- Alle **158 Standorte** mit **795 Terminen** als gruppierte Marker auf der Karte.
- Popup je Standort mit vollständiger Adresse und allen Abholterminen
  (`Freitag, 13.02.2026 · 09:00–10:30 Uhr`); vergangene Termine ausgegraut,
  der nächste hervorgehoben.
- Seitenleiste mit Suche (Straße/Stadtteil), Stadtteil-Filter, **Zeitraum-Filter**
  (Schnellwahl 1 Woche / 1 Monat oder freie Von–Bis-Auswahl), „Nur kommende
  Termine“ und „Standort in meiner Nähe“ (Geolocation → nächster Standort).
- Liste als Fahrplan: nach Tag gruppiert, mit Uhrzeit, synchron mit der Karte.
- Nach dem letzten Termin des Jahres weist die Seite darauf hin und verlinkt die Recyclinghöfe.
- **In den Kalender** (`.ics`): einzelner Termin oder alle kommenden Termine eines
  Standorts; mit Europe/Berlin-Zeitzone, für Google/Apple/Outlook.
- **Drei Sprachen**: Deutsch, English und **Deutsch (Leichte Sprache)** –
  automatisch nach Systemsprache, manuell umschaltbar (Auswahl wird gemerkt).

Die Seite ist eine einzelne, eigenständige `index.html` (Daten eingebettet,
keine Server- oder Build-Schritte nötig – auch per `file://` lauffähig). Auf
GitHub Pages wird sie per GitHub Actions automatisch bei jedem Push veröffentlicht
(`.github/workflows/deploy.yml` führt `build.py` aus, das `data.json` in die Seite
einbettet).

## Datenherkunft

- **Termine:** © Stadtreinigung Hamburg –
  [Auszug_INFO_Mobile_Problemstoffsammlung_2026.pdf](https://files.stadtreinigung.hamburg/website/download/PDF/Auszug_INFO_Mobile_Problemstoffsammlung_2026.pdf)
- **Karte:** © OpenStreetMap-Mitwirkende ([ODbL](https://opendatacommons.org/licenses/odbl/))

> Hinweis: Dies ist eine inoffizielle Visualisierung und kein Angebot der
> Stadtreinigung Hamburg. Verbindlich sind ausschließlich die offiziellen Angaben.

## Daten neu erzeugen

Sobald die Stadtreinigung den Plan für ein neues Jahr veröffentlicht:

```sh
nix-shell -p "python3.withPackages(ps: [ps.pdfplumber])" --run "python3 update.py 2027"
```

`update.py` lädt das PDF, liest es aus (`parse.py`), ergänzt Koordinaten (`geocode.py`, OSM
Nominatim, 1 Anfrage/Sek., gecacht), baut die Seite (`build.py`) und listet neue und
weggefallene Standorte. Es bricht ab, wenn das PDF noch fehlt, die Wochentage nicht zum Jahr
passen oder eine Uhrzeit fehlt (dann in `OVERRIDES` in `parse.py` nachtragen). Jahr und
PDF-Link auf der Seite kommen aus `data.json`.

### Wie das Parsing funktioniert

`pdftotext` scheitert an dem Layout: zwei Spalten werden verschränkt und die
Zeitfenster-Symbole (`■✚●▲★◆`) sitzen auf einer leicht versetzten Grundlinie.
`parse.py` arbeitet daher auf Wortebene mit Koordinaten: Spalten per x-Position
trennen, Zeilen über die vertikale Mitte clustern, und jedes Datum geometrisch
mit dem Symbol rechts daneben paaren. Wochentage werden aus dem ISO-Datum neu
berechnet (das PDF enthält vereinzelt falsch gedruckte Wochentage).

## Lizenz

Code: MIT. Daten unter den oben genannten Lizenzen der jeweiligen Quellen.
