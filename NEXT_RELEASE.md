# Nächstes Release – Änderungsprotokoll

> Diese Datei sammelt alle Änderungen seit v5.12.0 für die GitHub-Release-Beschreibung (nächste Version: noch offen).
> Bitte ergänzen, sobald neue Features / Fixes fertig sind.
> Inhalt von v5.12.0: siehe CHANGELOG.md bzw. git-Historie dieser Datei.

---

## Neue Features

*(noch leer)*

---

## Verbesserungen

- **Farbige Symbole für Aktualisieren und Vollansicht** – in den Chart-Kacheln, passend zur Lupe. Der Knopf für die Vollansicht ist nicht mehr höher als die anderen.
- **Schnellerer Start der Chart-Übersicht** – Beim Start wurde jede Kachel doppelt geladen. Jetzt reicht ein Abruf pro Symbol, das entlastet auch Yahoo.

---

## Bug-Fixes

- **Chart-Kacheln: Zeitraum und Daten passten nicht zusammen** – Eine Kachel konnte „1 Jahr“ anzeigen, aber nur die Daten eines Monats enthalten (Kursverlauf und Performance falsch). Das passierte beim Start, beim schnellen Wechsel des Zeitraums und nach einer Änderung des Zeitraums in der Vollansicht. Ein älterer, langsamerer Abruf überschreibt die neuen Daten jetzt nicht mehr, und nach der Vollansicht lädt die Kachel den neuen Zeitraum.
- **Chart-Kacheln: Edelmetalle (XAU, XAG …) beim globalen Zeitraum** – Der Wechsel des globalen Zeitraums lud ein falsches Yahoo-Symbol statt des Rohstoffkurses.
- **Portfolio-Chart: „Ø Kauf: nan“** – Liefert Yahoo für den letzten Tag noch keinen Schlusskurs, fehlte die Kaufpreis-Linie, und „Mein G&V“ zeigte „nan“. Jetzt gilt der letzte vorhandene Kurs, auch in Performance-Auswertungen (Watchlist, Branchen, Balance, AI-Balance), im Excel-Export und beim Jahresend-Wechselkurs im Steuerauszug.
- **Chart-Kacheln: Zielkurs und Beta** – verschwanden nach dem Wechsel des globalen Zeitraums. Sie bleiben jetzt sichtbar.

---

## Entfernt

*(noch leer)*

---

## Status
- v5.11.1 released am 18.12.2026 (Tag `v5.11.1` = Commit ad8d36ad), Update-Test 5.11.0 → 5.11.1 erfolgreich
- v5.11.2 released am 18.12.2026 (Tag `v5.11.2` = Commit 557b1bee), Update-Test 5.11.1 → 5.11.2 erfolgreich, Homepage hochgeladen
- v5.12.0 released am 19.12.2026 (Tag `v5.12.0` = Commit 11809be3), Prüfsummen verglichen. Update-Test 5.11.2 → 5.12.0 erfolgreich (alle Varianten), Homepage hochgeladen

## Release-Checkliste (am Release-Tag)
- [ ] Neue Version in `stock_monitor.py` (APP_VERSION) und `meson.build`
- [ ] Version in Homepage (DE/EN)
- [ ] CHANGELOG
- [ ] metainfo.xml (2×, auch in `fp/`): neuer `<release>`-Eintrag mit Datum
- [ ] Ordner `Windows/` vollständig füllen
- [ ] Windows-EXE bauen, ZIP mit `create_release_zip.bat` erstellen (keine Benutzerdateien im ZIP)
- [ ] DMG auf dem MacBook bauen (aus dem Ordner `Windows/`)
- [ ] Flatpak bauen und kurz durchklicken
- [ ] Commit, Tag, GitHub-Release zuerst als Entwurf, Prüfsummen vergleichen, dann veröffentlichen
- [ ] `fp/io.github.StockMonitorCH.stock-monitor.yml`: `tag`/`commit` auf das neue Release
- [ ] GitHub-Release-Text: neue Features zuerst, Verbesserungen, Bug-Fixes zuletzt
- [ ] Update-Pfad testen (5.12.0 → neue Version)
- [ ] Homepage hochladen, sobald das Release online ist
- [ ] PDFs in `HomePage/docs/` (DE/EN) auf die neue Version nachführen, alte Fassungen nach `Alt/`
- [ ] Diese Datei nach dem Release zurücksetzen

## Ideen / Backlog

- [x] (20.12.2026) Chart-Kachel zeigte „1 Jahr“, die Daten umfassten aber nur einen Monat. Hauptursache: Jede Kachel startete beim Erzeugen einen Abruf mit „1 Monat“, der den Sammel-Download überschreiben konnte; dazu fehlte das Neuladen nach der Vollansicht. Simuliert geprüft (alt/neu) und vom User am Bildschirm bestätigt.
- [x] (20.12.2026) Portfolio-Chart: „Ø Kauf: nan“, wenn die letzte Kurszeile keinen Schlusskurs hat (`_on_data_ready`, `_last_close`).
- [x] (20.12.2026) `fp/sources/` aufgeräumt: alte App-Kopie (v5.7.4) und unbenutzte Pakete entfernt, nur lxml und yfinance bleiben (vom Manifest gebraucht). `build_deb.sh` entfernt, kein Debian-Paket mehr. Echter Flatpak-Build folgt beim nächsten Release.
- [ ] Steuerauszug mit echtem Portfolio prüfen (CH-Saldo per heute vs. Konto-Fenster, DE/AT/US-Reiter „Realisierte Gewinne“). Formularfeld-Nummern (Anlage KAP 20/23, E1kv KZ 994/892) vor Release gegen aktuelle Formulare prüfen.
- [x] 4K mit 150 % Skalierung: mittleres Button-Layout der Übersicht (< 2400 px Full-HD-Layout, 2400–2999 zwei Zeilen mit vollen Beschriftungen, ab 3000 4K-Layout). Virtuell gemessen (DE/EN, 1920–3840 px).
- [x] (v5.12.0, am 19.12.2026 vom User geprüft, in Ordnung) macOS: Schriftkorrektur auf dem MacBook prüfen (Portfolio-Administration, Dividenden, Konto, Screener, Aktienbewertung, Steuern, Hauptfenster): keine grossen Abstände, Emojis farbig.
- [ ] Mittleres Button-Layout am echten Bildschirm prüfen (KDE 150 %, Windows 150 %).
- [x] Full HD: Übersicht am echten Bildschirm prüfen, mit 100 %, 125 % (zwei Button-Zeilen) und 150 % (drei Button-Zeilen, schmalere Spalten). Virtuell gemessen: 1280–1600 px, DE/EN. Full HD vom User geprüft, Auflösung und Dark Mode in Ordnung (19.12.2026); 125 % und 150 % auf dem 15.4"-Notebook (Windows) ebenfalls in Ordnung. Kopfzeile des Hauptfensters bei 150 % danach korrigiert → am Notebook noch bestätigen.
- [ ] Swissquote-Import: Kapitalerhöhung/Bezugsrechte (z.B. Credit Suisse 2022: „Ausgabe von Anrechten“, „Kapitalerhöhung“) werden nicht als Wertschriften importiert → Abgleich zeigt CHF −90.30. Nur umsetzen, falls es bei aktuellen Titeln wieder vorkommt.
- [ ] Generischer CSV-Import: Kontobewegungen (Einzahlung, Zinsen, Gebühren) per Schlüsselwort + Spalte „Nettobetrag“ – sinnvoll erst zusammen mit einer Währungsspalte (siehe unten).
- [ ] Februar 2027: `dividend_lists.json` nach S&P-Rebalancing (Ende Januar) erneut abgleichen; Kenvue-Übernahme, GPC-Aufspaltung beachten
- [ ] Börsenfeiertage nach offiziellen Kalendern ergänzen: Hongkong 2028 (Mondkalender, Liste 2026/27 prüfen), Shanghai/Shenzhen, Korea, Singapur, Indien, Tel Aviv (Handel Mo–Fr seit 2026) – erst wenn die Börsen sie veröffentlicht haben; in `market_data.py` unter `_MANUAL_HOLIDAYS`
- [ ] Generischer CSV-Import: optionale Währungsspalte (Auto-Erkennung + Spalten-Dialog), dann Swissquote-Regeln übernehmen (Börsensuffix aus Handelswährung, GBP→Pence, EUR-Börsen bevorzugen). Erst umsetzen, wenn eine echte Beispiel-CSV einer anderen Bank vorliegt.
- [ ] Staking im Dividendenkonto / Steuerauszug: bewusst nicht umgesetzt (ca. 0.1 % des Portfolios, Swissquote-Steuerauszug ist massgebend). Falls doch: Ertrag zum Kurs am Zuflusstag, länderspezifische Regeln (CH Einkommen, AT erst bei Verkauf, DE Freigrenze) einzeln prüfen.
- [x] Analysten-Ampel: eigene Berechnung statt Yahoo-Label (gewichteter Mittelwert) – `analyst_data.py`, gleiche Formel wie Chart Monitor (19.12.2026). Neue Datei, gehört in jeden Build.
- [ ] Stresstest Komplex: Zinserhöhungs-Szenario einbauen
- [x] (v5.12.0) `theme.py`, Schritt 1 (19.12.2026): alle Dark-Abfragen zentral (`theme.is_dark()`), mehrfach genutzte Farbpaare zentral (`theme.color()`, `row_bg()`, `chart_colors()`, `mc_row_colors()`). Aussehen unverändert (Code-Vergleich Hell/Dunkel + Fenstertest alt/neu). Eingetragen in `meson.build` und `build_exe.bat`; beim Kopieren nach `Windows/` muss `theme.py` dabei sein.
- [x] (v5.12.0) Dark Mode: Kontrast gemessen und schlecht lesbare Stellen behoben (19.12.2026). Vom User am Bildschirm geprüft, in Ordnung. Update-Fenster nur simuliert geprüft (hell/dunkel: Hinweis, Flatpak, Download); echt erst beim Update-Test nach dem Release.
- [x] (v5.12.0) `theme.py`, Schritt 2 (19.12.2026): auch die einmaligen Farbpaare und Stil-Blöcke zentral; ETF-Fenster und PF-Bewertung als Farbsatz (`theme.palette()`). Bewusst lokal: berechnete Farbverläufe in `komplex.py` und Hilfe-CSS. Ursprünglicher Plan:
- [x] (v5.12.0) Zentrales Dark-Mode-Theme `theme.py`: eine Dark-Erkennung, Farben nach Bedeutung (Zeile pessimistisch/optimistisch, positiv/negativ, Infobox, Trennlinie, Link) mit Hell-/Dunkel-Variante. Start mit exakt den heutigen Farben, ab dann für Neues verwenden, Bestehendes Fenster für Fenster beim Anfassen umstellen (ca. 720 feste Farben in stock_monitor.py). Optional: automatischer Dark-Mode-Kontrasttest.
- [ ] (später, nach theme.py) Zentraler Bildschirm-Helfer: verfügbare Fläche des Fensters + Grössenklassen (schmal < ~1600 / Full HD ≤ 1920 / WQHD ≤ 2560, auch 4K 150 % / 4K > 2560, logische Pixel). Heute ca. 60 eigene Abfragen mit uneinheitlichen Grenzen (`_is_fullhd` mal ≤ 1920, mal ≤ 2560) und teils `primaryScreen().geometry()` statt Fenster-Bildschirm ohne Taskleiste. Erster Schritt ohne Verhaltensänderung (jede Stelle behält ihre Grenze), danach vereinheitlichen; langfristig „messen und umbrechen“ statt fester Klassen. Pro Fenster testen: Full HD 100/125/150 %, WQHD, 4K 100/150 %.
  - **Regel für beide:** Umstellen darf das Aussehen nicht ändern. Einen zentralen Wert (Farbe, Grenze) erst ändern, wenn alle Fenster, die ihn nutzen, umgestellt sind – sonst sehen umgestellte und alte Fenster unterschiedlich aus.
