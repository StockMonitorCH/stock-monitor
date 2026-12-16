# Nächstes Release – Änderungsprotokoll

> Diese Datei sammelt alle Änderungen seit v5.10.0 für die GitHub-Release-Beschreibung (Release: v5.11.0).
> Bitte ergänzen, sobald neue Features / Fixes fertig sind.
> Inhalt von v5.10.0: siehe CHANGELOG.md bzw. git-Historie dieser Datei.

---

## Neue Features

*(noch leer)*

---

## Verbesserungen

- **Charts vergleichen: Favoriten** – Neben „➕ Weitere Aktie…“ gibt es ein Favoriten-Dropdown. Eine Aktie aus den Favoriten wird damit direkt in den Vergleich aufgenommen, ohne Namenssuche. Ist sie schon in der Liste, wird sie nur angehakt.

- **Konto-Buchungen: Bearbeiten nur wo möglich** – Im Buchungsfenster eines Kontos ist „Bearbeiten“ nur noch aktiv, wenn die markierte Buchung bearbeitet werden kann (automatisch erkannte Dividenden). Enthält die Liste gar keine solche Buchung (z. B. nur Bank-CSV und Käufe/Verkäufe), wird der Button ausgeblendet. „Löschen“ ist bei Käufen und Verkäufen aus dem Portfolio deaktiviert. Ein Tooltip erklärt jeweils, warum.

- **Englisch: „Komplex“ heisst jetzt „Advanced“** – Button im Stresstest, Fenstertitel („Advanced Analysis“) und Hilfe zeigten in der englischen Oberfläche das deutsche Wort. Deutsch unverändert.

- **Übersicht auf Full HD: „Entsperren“ in der Mitte** – Portfolio-Name und „🔒 Entsperren“ stehen jetzt in der Währungszeile in der Fenstermitte statt links in der zweiten Button-Zeile. Der Link wird nicht mehr abgeschnitten, und die Buttons haben mehr Platz. QHD und 4K unverändert.

- **Flatpak: aktualisierte Qt-Basis (PyQt 6.11)** – Die Flatpak-Version baut jetzt auf KDE-Plattform und PyQt BaseApp 6.11 auf (bisher 6.10, von Flathub nicht mehr unterstützt). Damit kommen aktuelle Sicherheits- und Fehlerkorrekturen von Qt (6.11.3). Für Benutzer sonst unverändert. Windows- und macOS-Version nicht betroffen.

---

## Bug-Fixes

- **Gesperrtes Portfolio: Warnung vor Datenverlust beim Öffnen** – Wurde nach einem Neustart im gesperrten Zustand etwas geändert und danach dasselbe Portfolio mit Passwort geöffnet („Ersetzen“), wurde der ältere gespeicherte Stand geladen, und die Änderungen gingen ohne Warnung verloren. Die Abfrage beim Öffnen weist jetzt auf ungespeicherte Änderungen hin. Beim eigenen Portfolio bietet sie zusätzlich „🔓 Aktuellen Stand behalten und entsperren“ an (wie der Link „Entsperren“, vorherige Version bleibt als Sicherung).

- **Portfolio-Datei: Branchen-Cache nicht mehr doppelt gespeichert** – Im Feld für den Kurs-Cache wurde seit v5.0 versehentlich nochmals der Branchen-Cache gespeichert. Das Feld wurde nie gelesen. Es bleibt jetzt leer, die Datei wird etwas kleiner. Ältere Portfolio-Dateien lassen sich unverändert öffnen.

- **Favoriten: Börsenplatz wird ergänzt** – Wurde im Favoriten-Dialog ein Symbol ohne Börsenplatz eingegeben (z. B. 285A statt 285A.T für Kioxia), wurde es unverändert übernommen, und Yahoo lieferte dafür keine Kurse. Das Symbol wird jetzt wie bei der Kauf-Erfassung automatisch ergänzt (285A → 285A.T, SREN → SREN.SW), und die App zeigt an, was ergänzt wurde.

- **Währungsumrechnung für alle Währungen** – Aktien in Währungen, die nicht fest hinterlegt waren (z. B. Dänische Kronen bei ISS.CO, aber auch NOK, PLN, HKD u. a.), wurden in der Übersicht und in einigen Auswertungen 1:1 als US-Dollar gerechnet. Kurswert und Einstandswert waren dadurch stark überhöht. Die Umrechnung funktioniert jetzt für jede Währung, die Yahoo liefert, auch für Pence (GBp), südafrikanische Cents (ZAc) und israelische Agorot (ILA).

- **Dividenden-Rendite je Aktie bei Fremdwährungen** – Im Fenster „Dividenden Details“ wurden die Dividenden in der Kurswährung (z. B. Pence bei RR.L, Dänische Kronen bei ISS.CO, Euro, Franken) 1:1 als US-Dollar gezählt. Bei Londoner Aktien war die Rendite dadurch rund 100-fach zu hoch (RR.L zeigte 61 % statt unter 1 %), bei anderen Währungen je nach Kurs zu hoch oder zu tief. Die Dividenden werden jetzt mit demselben Kurs umgerechnet wie Einstand und Kurswert.

- **Portfolio-Bewertung in der gewählten Währung** – Die regelbasierte Portfolio-Bewertung zeigte „investiert“ und „aktuell“ immer in US-Dollar. Die Beträge erscheinen jetzt in der Währung, die in der Übersicht gewählt ist (USD, CHF, EUR oder GBP). Gesamtrendite und „Positionen im Plus/Minus“ werden gleich gerechnet wie in der Übersicht (Einstand zum Wechselkurs am Kauftag).

- **Export der Übersicht: falsche Beträge** – Beim Exportieren der Übersicht wurden Kaufwert, aktueller Wert und G/V aus den CHF-Einstandswerten mit dem Dollar-Umrechnungskurs berechnet. Bei der Anzeige in CHF waren die Beträge dadurch rund 20 % zu tief, bei USD standen Franken-Beträge als Dollar in der Datei. Der Export enthält jetzt dieselben Zahlen wie die Übersicht auf dem Bildschirm, auch in der Summenzeile und beim Performance-Beitrag.

- **Börsenfeiertage Hongkong ergänzt** – Für 2026 und 2027 fehlten zehn Feiertage (z. B. Ching Ming, Buddhas Geburtstag, Drachenbootfest, Chung Yeung). Die Börsenzeiten und die Prüfung des Verkaufsdatums behandelten sie als normale Handelstage.

---

## Entfernt

*(noch leer)*

---

## Status
- v5.10.0 released am 16.11.2026 (Tag `v5.10.0` = Commit 8f7db408)
- Nächste Version: v5.11.0, Release vor den Feiertagen (Version gesetzt am 16.12.2026 in App, meson.build, metainfo, CHANGELOG, Homepage)
- Dark-Mode-Theme (`theme.py`): v5.12.0

## Release-Checkliste (am Release-Tag)
- [ ] Commit aller Änderungen, Tag auf GitHub
- [x] metainfo.xml (2×, auch in `fp/`): Eintrag 5.11.0 eingefügt
- [x] Datum in beiden metainfo.xml und CHANGELOG: 16.12.2026
- [x] Screenshot `komplex_EN.png` neu gemacht (Fenstertitel „Advanced Analysis“), in `screenshots/` und `HomePage/screenshots/`
- [ ] Homepage erst hochladen, wenn das GitHub-Release mit .flatpak und .dmg 5.11.0 online ist
- [ ] `fp/io.github.StockMonitorCH.stock-monitor.yml`: `tag`/`commit` auf das neue Release (erst nachdem der Tag existiert); `runtime-version`/`base-version` stehen bereits auf 6.11
- [x] Windows-EXE bauen (`build_exe.bat`) + Flatpak bauen; Flatpak kurz durchklicken (inkl. Weltkarte/WebEngine, wegen Qt 6.11)
- [ ] Update-Pfad testen (5.10.0 → neu), siehe Checkliste „Updates müssen immer funktionieren“
- [ ] GitHub-Release-Text: neue Features zuerst, Verbesserungen, Bug-Fixes zuletzt

## Ideen / Backlog

- [ ] Steuerauszug mit echtem Portfolio prüfen (CH-Saldo per heute vs. Konto-Fenster, DE/AT/US-Reiter „Realisierte Gewinne“). Formularfeld-Nummern (Anlage KAP 20/23, E1kv KZ 994/892) vor Release gegen aktuelle Formulare prüfen.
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
