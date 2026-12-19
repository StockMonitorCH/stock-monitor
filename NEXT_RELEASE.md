# Nächstes Release – Änderungsprotokoll

> Diese Datei sammelt alle Änderungen seit v5.11.2 für die GitHub-Release-Beschreibung (geplant: v5.12.0).
> Bitte ergänzen, sobald neue Features / Fixes fertig sind.
> Inhalt von v5.11.2: siehe CHANGELOG.md bzw. git-Historie dieser Datei.

---

## Neue Features

- **Analysten-Ampel mit Stimmenverteilung** – Im Info-Fenster einer Aktie steht jetzt neben jedem Licht, wie viele Analysten diese Einstufung vergeben, mit Balken und dem Stand vor 3 Monaten. Darunter die durchschnittliche Einstufung (1 = Stark kaufen, 5 = Stark verkaufen) und ob die Analysten positiver oder vorsichtiger geworden sind. Unter dem Zielkurs steht neu auch der aktuelle Kurs.
- **Einstufung selbst berechnet** – Ampel, Aktienbewertung und AI-Balance berechnen die Einstufung jetzt einheitlich aus den Analysten-Stimmen statt die fertige Yahoo-Einstufung zu übernehmen, die den Stimmen teils widerspricht (z.B. Intel: Yahoo „Kaufen“, 33 von 48 Analysten „Halten“). Einzelne Bewertungen können sich dadurch leicht ändern.

---

## Verbesserungen

- **Chart-Kacheln: Auswahlfelder nutzen den Platz besser** – Das Zeitraum-Feld richtet sich nach dem gewählten Text, „Eigener Zeitraum“ ist ab Full HD mit 100 % vollständig lesbar. „★ Favoriten“ wird nur noch gekürzt, wenn der Platz wirklich fehlt.
- **Lupe für die Namenssuche** – Grösser und farbig, in den Charts und in der Watchlist.

---

## Bug-Fixes

- **Portfolio-Übersicht: abgeschnittene Button-Beschriftungen (4K mit 150 % Skalierung)** – Auf Bildschirmen mit 2048 bis 2999 px logischer Breite (z.B. 27"/32" 4K mit 150 %, WQHD) war die obere Button-Zeile zu voll, Beschriftungen wie „Portfolio-Performance“ oder „AI-Balance“ waren abgeschnitten. Die Buttons sind jetzt auf zwei Zeilen verteilt und vollständig lesbar. Full HD und 4K mit 100 % bleiben unverändert.
- **Analysten-Ampel: falsches Gelb** – Aktien mit der Yahoo-Einstufung „underperform“ (z.B. Hapag-Lloyd) zeigten Gelb „Halten“ statt Rot, ebenso Titel ganz ohne Analysten-Daten. Ohne Daten leuchtet jetzt kein Licht. Der Text nennt nur noch die Analysten, die wirklich kaufen bzw. verkaufen empfehlen.
- **Aktienbewertung: Abzug bei tiefem Kursziel** – Liegt das Analysten-Kursziel mehr als 15 % unter dem Kurs, gilt jetzt der vorgesehene stärkere Abzug (0.5 statt 0.25 Sterne bei der Analystenempfehlung).
- **Update-Fenster: nie eine ältere Version anbieten** – „Nach Updates suchen“ meldete jede abweichende Version als Update, auch eine ältere.
- **Chart-Kacheln: abgeschnittene Kürzel** – Längere Symbole wie SREN.SW oder NOVO-B.CO waren im Eingabefeld abgeschnitten (v.a. 4K mit 150 % und kleine Bildschirme). Das Feld richtet sich jetzt nach dem Kürzel, die Buttons behalten ihre Grösse; bei wenig Platz wird die Schrift im Feld etwas kleiner.
- **Hauptfenster: abgeschnittene Kopfzeile bei Full HD mit 150 % Skalierung** – Auf schmalen Bildschirmen (unter 1500 px, z.B. Notebook mit 150 % oder 1366 px) waren Beschriftungen abgeschnitten und überlappten sich. Die Buttons sind dort jetzt auf drei Zeilen verteilt. Ab 1500 px bleibt alles unverändert.
- **Portfolio-Übersicht: zu breit bei Full HD mit Skalierung** – Bei 125 % und 150 % (1536 bzw. 1280 px) und auf kleinen Laptops ragte die Übersicht rechts über den Bildschirm hinaus, samt „Schliessen“. Buttons, Tabellenspalten und Summenzeile passen sich jetzt an. Full HD mit 100 % bleibt unverändert.
- **Fehlendes Minuszeichen bei Verlusten** – In der Portfolio-Übersicht (Spalte G&V, Summenzeile, Export) sowie bei der Differenz in AI-Balance und Rebalancing waren negative Beträge nur rot, ohne Minus.
- **macOS: Text mit grossen Abständen** – In mehreren Fenstern wurden Beschriftungen und Zahlen mit der Emoji-Schrift gezeichnet („4 1 . 0“). Die Emoji-Schrift wird auf dem Mac jetzt überall nur noch für Emojis verwendet.
- **Dark Mode: schlecht lesbare Stellen** – Im Update-Fenster, in den Finanzdaten (Tabellenkopf), im Portfolio-Vergleich und im Dividendenkalender stand weisse Schrift auf hellem Grund. Statuszeilen, Titel, Steuerbeträge sowie Gewinn-/Verlustzahlen waren zu dunkel. Alles ist jetzt gut lesbar, der helle Modus bleibt unverändert.
- **Stresstest: Beschriftung „Tiefpunkt“** – wurde von der Kurve überdeckt. Sie steht jetzt frei unter dem Tiefpunkt.
- **ETF-Holdings: YTD im Dark Mode** – ein negatives YTD wurde grün statt rot angezeigt.
- **Chart aus dem Portfolio: falscher Kaufpreis bei Fremdwährungen** – Bei Aktien, die nicht in USD notieren (z.B. NESN.SW, SAP.DE), waren die Kaufpreis-Linie und „Mein G&V“ im Chart falsch, weil der Wechselkurs fehlte; bei Londoner Titeln in Pence (z.B. VOD.L) sogar um den Faktor 100. Beides stimmt jetzt und erscheint, sobald der Wechselkurs geladen ist.
- **Spaltentitel „G&V“** – wurde in der Portfolio-Übersicht als „GV“ angezeigt (englisch „P&L“ als „PL“).

---

## Entfernt

*(noch leer)*

---

## Status
- v5.11.1 released am 18.12.2026 (Tag `v5.11.1` = Commit ad8d36ad), Update-Test 5.11.0 → 5.11.1 erfolgreich
- v5.11.2 released am 18.12.2026 (Tag `v5.11.2` = Commit 557b1bee), Update-Test 5.11.1 → 5.11.2 erfolgreich, Homepage hochgeladen
- v5.12.0 released am 19.12.2026 (Tag `v5.12.0` = Commit 11809be3), Prüfsummen verglichen. Update-Test 5.11.2 → 5.12.0 erfolgreich, Homepage hochgeladen

## Release-Checkliste (am Release-Tag)
- [x] Version 5.12.0 in `stock_monitor.py` (APP_VERSION) und `meson.build`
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
- [x] Update-Pfad testen (5.11.2 → 5.12.0)
- [x] Homepage hochladen, sobald das Release online ist

## Ideen / Backlog

- [ ] Chart-Kachel zeigte „1 Jahr“, die Daten umfassten aber nur einen Monat (SREN.SW, AMD am 19.12.2026, nach „Anwenden“ richtig). Verdacht: Schliessen der Vollansicht übernimmt den Zeitraum ohne neu zu laden (`_sync_zoom_state_back`).
- [ ] Portfolio-Chart: „Ø Kauf: nan“, wenn die letzte Kurszeile keinen Schlusskurs hat (`_on_data_ready`, `_last_close`).
- [ ] Klären, ob `fp/sources/` (alte Kopie der App) noch gebraucht wird.
- [ ] Steuerauszug mit echtem Portfolio prüfen (CH-Saldo per heute vs. Konto-Fenster, DE/AT/US-Reiter „Realisierte Gewinne“). Formularfeld-Nummern (Anlage KAP 20/23, E1kv KZ 994/892) vor Release gegen aktuelle Formulare prüfen.
- [x] 4K mit 150 % Skalierung: mittleres Button-Layout der Übersicht (< 2400 px Full-HD-Layout, 2400–2999 zwei Zeilen mit vollen Beschriftungen, ab 3000 4K-Layout). Virtuell gemessen (DE/EN, 1920–3840 px).
- [ ] macOS: Schriftkorrektur auf dem MacBook prüfen (Portfolio-Administration, Dividenden, Konto, Screener, Aktienbewertung, Steuern, Hauptfenster): keine grossen Abstände, Emojis farbig.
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
