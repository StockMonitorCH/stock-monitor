# Nächstes Release – Änderungsprotokoll

> Diese Datei sammelt alle Änderungen seit v5.11.0 für die GitHub-Release-Beschreibung (geplant: v5.11.1).
> Bitte ergänzen, sobald neue Features / Fixes fertig sind.
> Inhalt von v5.11.0: siehe CHANGELOG.md bzw. git-Historie dieser Datei.

---

## Neue Features

*(noch leer)*

---

## Verbesserungen

- **Aktualisierte Kursdatenquelle (yfinance 1.9.0)** – Die App nutzt die neueste Version der Bibliothek für die Yahoo-Kursdaten. Die bisherige Schnellabfrage für Kurse und Währungen (`fast_info`), die yfinance bald entfernt, ist durch eine eigene, ebenso schnelle Abfrage ersetzt. Wo bisher nur das Kürzel stand (z.B. Monte-Carlo-Szenarien), erscheint jetzt der Firmenname.

- **Flatpak-Update: Button „Jetzt neu starten“** – Nach der Installation zeigt das Update-Fenster die Buttons „Jetzt neu starten“ und „Später neu starten“. Der Neustart speichert die Einstellungen und öffnet die neue Version.

---

## Bug-Fixes

- **Portfolio-Übersicht: Buttons flackerten (4K mit Skalierung)** – Auf grossen Bildschirmen mit Windows-Skalierung (z.B. 32" 4K mit 150 %) sprang der Button „Konto“ in der zweiten Button-Reihe ständig hin und her, und alle Portfolio-Fenster flackerten. Die Ausrichtung unter „Dividenden“ bleibt jetzt im verfügbaren Platz und kommt sofort zur Ruhe. *(nach v5.11.1)*

- **Flatpak-Update: Hinweis auf den Neustart fehlte** – Nach dem Update kam die Meldung „Bitte starte die App neu“ teilweise nicht. Die App prüft jetzt zusätzlich selbst, ob die neue Version installiert ist, und zeigt den Hinweis direkt im Update-Fenster.

- **macOS: „Stock Monitor ist beschädigt“ nach dem ersten Start** – Die Mac-Version (DMG) schrieb ihre Logdatei in das eigene Programmpaket. Damit stimmte die Signatur nicht mehr, und macOS konnte die App beim nächsten Öffnen als beschädigt melden. Das Log liegt jetzt unter `~/Library/Logs/Stock Monitor/`. Die App-Store-Version war nicht betroffen.

- **Flatpak-Update: alte Update-Dateien werden gelöscht** – Heruntergeladene Pakete (je rund 170 MB) blieben nach jedem Update im Cache liegen und konnten zusammen mehrere GB belegen. Sie werden jetzt nach der Installation gelöscht, vorhandene alte Pakete beim nächsten Start.

---

## Entfernt

*(noch leer)*

---

## Status
- v5.11.0 released am 16.12.2026 (Tag `v5.11.0` = Commit aea7a212), Update-Test 5.10.0 → 5.11.0 am 16.12. erfolgreich (Windows + Flatpak; beim Flatpak fehlte der Neustart-Hinweis, siehe Bug-Fixes)
- Nächste Version: v5.11.1 (yfinance 1.9.0, `fast_info` ersetzt durch `yf_quick.py`, Flatpak-Neustart-Fix)
- Danach: v5.12.0 mit Dark-Mode-Theme (`theme.py`)

## Release-Checkliste (am Release-Tag)
- [x] Version 5.11.1 in `stock_monitor.py` (APP_VERSION) und `meson.build`
- [ ] Version in Homepage (DE/EN), CHANGELOG
- [ ] metainfo.xml (2×, auch in `fp/`): neuer `<release>`-Eintrag mit Datum
- [ ] Ordner `Windows/` vollständig füllen, Windows-EXE bauen, ZIP mit `create_release_zip.bat` erstellen (keine Benutzerdateien im ZIP)
- [ ] Flatpak bauen und kurz durchklicken (neue Datei `yf_quick.py` muss im Paket sein; yfinance 1.9.0 aus `fp/sources/`)
- [ ] Commit, Tag, GitHub-Release zuerst als Entwurf, Prüfsummen vergleichen, dann veröffentlichen
- [ ] `fp/io.github.StockMonitorCH.stock-monitor.yml`: `tag`/`commit` auf das neue Release
- [ ] GitHub-Release-Text: neue Features zuerst, Verbesserungen, Bug-Fixes zuletzt
- [ ] Update-Pfad testen (5.11.0 → 5.11.1). Der neue Neustart-Hinweis (Flatpak) greift erst beim Update danach, weil das Update noch der alte Code ausführt
- [ ] Homepage hochladen, sobald das Release online ist

## Ideen / Backlog

- [ ] Steuerauszug mit echtem Portfolio prüfen (CH-Saldo per heute vs. Konto-Fenster, DE/AT/US-Reiter „Realisierte Gewinne“). Formularfeld-Nummern (Anlage KAP 20/23, E1kv KZ 994/892) vor Release gegen aktuelle Formulare prüfen.
- [ ] 4K mit 150 % Skalierung (2560 px logisch, z.B. 32" 4K): Übersicht nutzt das 4K-Button-Layout, das dafür zu eng ist → bei < ca. 3000 px das zweizeilige Full-HD-Layout verwenden (zusammen mit Bildschirm-Helfern in v5.12.0).
- [ ] Full HD: neue Button-Anordnung der Übersicht (Konto neben Dividenden, Korrelation in Zeile 2) am echten Bildschirm prüfen, auch mit 125 % Skalierung.
- [ ] Swissquote-Import: Kapitalerhöhung/Bezugsrechte (z.B. Credit Suisse 2022: „Ausgabe von Anrechten“, „Kapitalerhöhung“) werden nicht als Wertschriften importiert → Abgleich zeigt CHF −90.30. Nur umsetzen, falls es bei aktuellen Titeln wieder vorkommt.
- [ ] Generischer CSV-Import: Kontobewegungen (Einzahlung, Zinsen, Gebühren) per Schlüsselwort + Spalte „Nettobetrag“ – sinnvoll erst zusammen mit einer Währungsspalte (siehe unten).
- [ ] Februar 2027: `dividend_lists.json` nach S&P-Rebalancing (Ende Januar) erneut abgleichen; Kenvue-Übernahme, GPC-Aufspaltung beachten
- [ ] Börsenfeiertage nach offiziellen Kalendern ergänzen: Hongkong 2028 (Mondkalender, Liste 2026/27 prüfen), Shanghai/Shenzhen, Korea, Singapur, Indien, Tel Aviv (Handel Mo–Fr seit 2026) – erst wenn die Börsen sie veröffentlicht haben; in `market_data.py` unter `_MANUAL_HOLIDAYS`
- [ ] Generischer CSV-Import: optionale Währungsspalte (Auto-Erkennung + Spalten-Dialog), dann Swissquote-Regeln übernehmen (Börsensuffix aus Handelswährung, GBP→Pence, EUR-Börsen bevorzugen). Erst umsetzen, wenn eine echte Beispiel-CSV einer anderen Bank vorliegt.
- [ ] Staking im Dividendenkonto / Steuerauszug: bewusst nicht umgesetzt (ca. 0.1 % des Portfolios, Swissquote-Steuerauszug ist massgebend). Falls doch: Ertrag zum Kurs am Zuflusstag, länderspezifische Regeln (CH Einkommen, AT erst bei Verkauf, DE Freigrenze) einzeln prüfen.
- [ ] Analysten-Ampel: eigene Berechnung statt Yahoo-Label (gewichteter Mittelwert)
- [ ] Stresstest Komplex: Zinserhöhungs-Szenario einbauen
- [ ] (v5.12.0) Zentrales Dark-Mode-Theme `theme.py`: eine Dark-Erkennung, Farben nach Bedeutung (Zeile pessimistisch/optimistisch, positiv/negativ, Infobox, Trennlinie, Link) mit Hell-/Dunkel-Variante. Start mit exakt den heutigen Farben, ab dann für Neues verwenden, Bestehendes Fenster für Fenster beim Anfassen umstellen (ca. 720 feste Farben in stock_monitor.py). Optional: automatischer Dark-Mode-Kontrasttest.
- [ ] (später, nach theme.py) Zentraler Bildschirm-Helfer: verfügbare Fläche des Fensters + Grössenklassen (schmal < ~1600 / Full HD ≤ 1920 / WQHD ≤ 2560, auch 4K 150 % / 4K > 2560, logische Pixel). Heute ca. 60 eigene Abfragen mit uneinheitlichen Grenzen (`_is_fullhd` mal ≤ 1920, mal ≤ 2560) und teils `primaryScreen().geometry()` statt Fenster-Bildschirm ohne Taskleiste. Erster Schritt ohne Verhaltensänderung (jede Stelle behält ihre Grenze), danach vereinheitlichen; langfristig „messen und umbrechen“ statt fester Klassen. Pro Fenster testen: Full HD 100/125/150 %, WQHD, 4K 100/150 %.
  - **Regel für beide:** Umstellen darf das Aussehen nicht ändern. Einen zentralen Wert (Farbe, Grenze) erst ändern, wenn alle Fenster, die ihn nutzen, umgestellt sind – sonst sehen umgestellte und alte Fenster unterschiedlich aus.
