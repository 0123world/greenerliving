# Greener Living – Website

Statische Fassung der Website „Greener Living – Wir holen den Wald in die Stadt“, die bisher mit Mobirise unter https://greenliving.mobirisesite.com veröffentlicht wurde.

Stylesheets, Schriften, Skripte und Bilder liegen vollständig in diesem Repository. Die Seiten laden nichts mehr von Mobirise- oder Google-Servern und laufen auf jedem beliebigen Webspace.

## Seiten

| Datei | Inhalt |
| --- | --- |
| `index.html` | Startseite |
| `page3.html` | Was wir machen |
| `page2.html` | Wer wir sind |
| `page6.html` | Inspirationen |
| `page7.html` | Projekt |
| `page5.html` | Partner |
| `page9.html` | Unsere Story |
| `page8.html` | Bürgerforschung |
| `page1.html` | Pandemieresilienz (verlinkt von der Seite Bürgerforschung) |
| `page10.html` | Förderung – Deutschland |
| `page11.html` | Förderung – Italien |
| `page4.html` | Mitmachen |
| `page12.html` | Spenden (PayPal) |

## Sprachen

Die Website gibt es auf Deutsch (Hauptordner), Italienisch (`it/`) und Englisch (`en/`). Der Sprachumschalter steht rechts im Menü und führt immer zur gleichen Seite in der anderen Sprache.

Die Seiten in `it/` und `en/` werden aus den deutschen Seiten erzeugt und nicht von Hand bearbeitet:

1. Deutsche Seite im Hauptordner ändern.
2. Übersetzung des geänderten Textes in `tools/translations.json` eintragen (deutscher Text → `it` / `en`).
3. `python3 tools/build_translations.py` ausführen.

Das Skript listet deutsche Texte auf, für die noch eine Übersetzung fehlt; sie bleiben bis dahin deutsch. Die Übersetzungen wurden maschinell erstellt und sollten von Muttersprachlern gegengelesen werden.

## Aufbau

- `assets/css/mbr-additional.css` – Farben, Schriftgrößen und die Einstellungen der einzelnen Abschnitte, erzeugt aus `project.mobirise`
- `assets/theme`, `assets/bootstrap`, `assets/dropdown`, `assets/tether`, `assets/web` – Mobirise-4-Theme, Bootstrap 4.5 und die Icon-Schrift
- `assets/fonts/rubik` – Schrift Rubik (SIL Open Font License)
- `assets/images` – Bilder
- `project.mobirise` – ursprüngliche Mobirise-Projektdatei; für die Website selbst nicht nötig

## Veröffentlichen mit GitHub Pages

1. Im Repository **Settings → Pages** öffnen.
2. Unter **Build and deployment** als Source **Deploy from a branch** wählen, dann Branch **main** und Ordner **/ (root)**, und speichern.
3. Nach ein bis zwei Minuten ist die Website unter `https://christian538.github.io/greenliving-website/` erreichbar.

Für private Repositories setzt GitHub Pages einen kostenpflichtigen Tarif voraus (z. B. GitHub Pro); andernfalls muss das Repository öffentlich sein.

## Lokal ansehen

Im Ordner des Repositories `python3 -m http.server` starten und http://localhost:8000 im Browser öffnen.
