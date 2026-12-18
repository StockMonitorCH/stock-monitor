# Nächstes Release – Änderungsprotokoll

> Diese Datei sammelt alle Änderungen seit v5.11.1 für die GitHub-Release-Beschreibung (geplant: v5.11.2).
> Bitte ergänzen, sobald neue Features / Fixes fertig sind.
> Inhalt von v5.11.1: siehe CHANGELOG.md bzw. git-Historie dieser Datei.

---

## Neue Features

*(noch leer)*

---

## Verbesserungen

*(noch leer)*

---

## Bug-Fixes

- **Portfolio-Übersicht: Buttons flackerten (4K mit Skalierung)** – Auf grossen Bildschirmen mit Skalierung (z.B. 32" 4K mit 150 %) sprang der Button „Konto“ in der zweiten Button-Reihe ständig hin und her, und alle Portfolio-Fenster flackerten. Die Ausrichtung unter „Dividenden“ bleibt jetzt im verfügbaren Platz und kommt sofort zur Ruhe.

---

## Entfernt

*(noch leer)*

---

## Status
- v5.11.1 released am 18.12.2026 (Tag `v5.11.1` = Commit ad8d36ad), Update-Test 5.11.0 → 5.11.1 erfolgreich
- v5.11.2 released am 18.12.2026 (Tag `v5.11.2` = Commit 557b1bee), Update-Test 5.11.1 → 5.11.2 erfolgreich, Homepage hochgeladen
- Danach: v5.12.0 mit Dark-Mode-Theme (`theme.py`)

## Release-Checkliste (am Release-Tag)
- [x] Version 5.11.2 in `stock_monitor.py` (APP_VERSION) und `meson.build`
- [x] Version in Homepage (DE/EN)
- [x] CHANGELOG
- [x] metainfo.xml (2×, auch in `fp/`): neuer `<release>`-Eintrag mit Datum
- [x] Ordner `Windows/` vollständig füllen
- [x] Windows-EXE bauen, ZIP mit `create_release_zip.bat` erstellen (keine Benutzerdateien im ZIP)
- [x] DMG auf dem MacBook bauen (aus dem Ordner `Windows/`)
- [x] Flatpak bauen und kurz durchklicken
- [x] Commit, Tag, GitHub-Release zuerst als Entwurf, Prüfsummen vergleichen, dann veröffentlichen
- [x] `fp/io.github.StockMonitorCH.stock-monitor.yml`: `tag`/`commit` auf das neue Release
- [x] GitHub-Release-Text: neue Features zuerst, Verbesserungen, Bug-Fixes zuletzt
- [x] Update-Pfad testen (5.11.1 → 5.11.2)
- [x] Homepage hochladen, sobald das Release online ist

## Ideen / Backlog

- [ ] Steuerauszug mit echtem Portfolio prüfen (CH-Saldo per heute vs. Konto-Fenster, DE/AT/US-Reiter „Realisierte Gewinne“). Formularfeld-Nummern (Anlage KAP 20/23, E1kv KZ 994/892) vor Release gegen aktuelle Formulare prüfen.
- [ ] **Priorität v5.12.0** – 4K mit 150 % Skalierung (2560 px logisch, Normalfall bei 27"/32" 4K): Übersicht nutzt das 4K-Button-Layout, das dafür zu eng ist → Button-Beschriftungen abgeschnitten (auch Linux/KDE 150 %, v5.11.1), unter Windows zusätzlich Flackern (behoben in 5.11.2). Weiche nach logischer Breite: bis ~2000 Full HD, ~2000–3000 mittleres Layout, ab ~3000 heutiges 4K-Layout (zusammen mit Bildschirm-Helfern). Testen: KDE-Skalierung auf 150 % stellen. Screenshot 18.12. (KDE 150 %): Zeile 1 abgeschnitten (Portfolio-Performance, Performance-Vergleich, Branchen-/Regionen-Verteilung, AI-Balance, je wenige px), Zeile 2 hat ~220 px Lücke zwischen Konto und Korrelation → Schnelllösung: AI-Balance in Zeile 2 vor Korrelation, Trennstrich „|“ nach Akt. weglassen.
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
