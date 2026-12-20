# Stock Monitor – Flatpak bauen

Das Flatpak holt den App-Code direkt von GitHub (Tag und Commit im Manifest).
Es muss nichts kopiert werden, aber **das Release muss vor dem Bauen als Tag gepusht sein**.

## Dateien

| Datei | Zweck |
|---|---|
| `io.github.StockMonitorCH.stock-monitor.yml` | Manifest: Runtime, Rechte, Tag/Commit der App |
| `python3-deps.yaml` | Python-Pakete mit Adresse und Prüfsumme |
| `sources/` | Nur Pakete, die `python3-deps.yaml` lokal einbindet (lxml, yfinance) |
| `requirements.txt` | Liste der Paketversionen |
| `xattr_shim.c` | Umgehung für einen Fehler mit bubblewrap ab 0.12.0 |

## Einmalig einrichten (Fedora)

```bash
sudo dnf install flatpak flatpak-builder gcc
flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
flatpak install --user flathub org.kde.Platform//6.11 org.kde.Sdk//6.11 \
  com.riverbankcomputing.PyQt.BaseApp//6.11
```

Die Versionsnummer muss zu `runtime-version` und `base-version` im Manifest passen.

## Bauen

1. Im Manifest `tag` und `commit` auf das neue Release setzen.
2. Bauen und Paket erstellen (`X.X.X` ersetzen):

```bash
cd "/home/tboner/Stock Monitor Releas/fp"
gcc -shared -fPIC -o xattr_shim.so xattr_shim.c -ldl
LD_PRELOAD="$PWD/xattr_shim.so" flatpak-builder --user --force-clean \
  --disable-rofiles-fuse --repo=repo build-dir io.github.StockMonitorCH.stock-monitor.yml
LD_PRELOAD="$PWD/xattr_shim.so" flatpak build-bundle \
  --runtime-repo=https://dl.flathub.org/repo/flathub.flatpakrepo \
  repo StockMonitor-X.X.X.flatpak io.github.StockMonitorCH.stock-monitor
```

- Ohne den Shim bricht der Build ab: `lsetxattr(security.selinux): Operation not supported`.
- `--runtime-repo` ist Pflicht. Sonst schlägt das Update aus der App fehl, wenn die KDE-Runtime fehlt.

## Testen

```bash
flatpak install --user --bundle StockMonitor-X.X.X.flatpak
flatpak run io.github.StockMonitorCH.stock-monitor
```

## Python-Paket aktualisieren

Version, Adresse und `sha256` in `python3-deps.yaml` anpassen, ebenso `requirements.txt`.
Liegt das Paket in `sources/`, dort die Datei ersetzen und die alte löschen.
