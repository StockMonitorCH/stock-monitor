"""
theme.py – zentrale Farben für Hell- und Dunkelmodus (seit v5.12.0)

Einzige Stelle für
  * die Dark-Mode-Erkennung:   theme.is_dark()
  * Farben nach Bedeutung:     theme.color("info_bg")
  * Zeilenfarben in Listen:    theme.row_bg(index)

Regeln
  * Neues verwendet nur noch theme.py, keine eigenen Abfragen oder Farbpaare.
  * Das Umstellen eines Fensters darf sein Aussehen nicht ändern.
  * Einen Wert hier erst ändern, wenn alle Fenster mit dieser Farbe umgestellt
    sind – sonst sehen alte und umgestellte Fenster unterschiedlich aus.
  * PDF-/Excel-Exporte sind immer hell und gehören nicht hierher.
"""

import re

from PyQt6.QtGui import QPalette
from PyQt6.QtWidgets import QApplication


# Name: (hell, dunkel)
_COLORS = {
    # ── Text ──────────────────────────────────────────────────────────────────
    "text":              ("#2c3e50", "#cdd6f4"),
    "heading":           ("#1a1a2e", "#e0e0e0"),
    "search_ring":       ("#1a73e8", "#5ba4f5"),   # Lupe: Rand
    "search_glass":      ("#cfe6ff", "#2c4a6b"),   # Lupe: Glas
    "search_handle":     ("#d9730d", "#f39c4a"),   # Lupe: Griff
    "icon_refresh":      ("#1e9e4a", "#4cd07d"),   # Symbol Aktualisieren
    "icon_fullscreen":   ("#8e44ad", "#c58be0"),   # Symbol Vollansicht
    "text_muted":        ("#666666", "#aaaaaa"),   # Nebentext
    "text_hint":         ("#555555", "#aaaaaa"),   # Hinweise, hell etwas kräftiger
    "text_hint_soft":    ("#7f8c8d", "#aaaaaa"),   # Hinweise, hell etwas blasser
    "text_muted_blue":   ("#6c7a89", "#9aa5b1"),   # Nebentext in Konto-Fenstern
    "progress_text":     ("#2980b9", "#74b9ff"),   # „wird geladen …“
    "warn_text":         ("#b9770e", "#f0b429"),
    "text_dim":          ("#888888", "#aaaaaa"),   # Nebentext auf Karten
    "text_table":        ("#333333", "#e0e0e0"),
    "title_blue":        ("#1f5c99", "#7fb8ec"),
    "status_blue":       ("#2471a3", "#7fb8ec"),
    "link":              ("#1565c0", "#6cb4ff"),
    "alert_title":       ("#b71c1c", "#ff6b6b"),

    # ── Gewinn / Verlust ──────────────────────────────────────────────────────
    "gain":              ("#1e8449", "#2ecc71"),
    "loss":              ("#c0392b", "#ff6b6b"),
    "loss_account":      ("#c0392b", "#e74c3c"),   # Dividendenkonto
    "loss_sector":       ("#922b21", "#ff6b6b"),   # Sektor-Beitrag in der Übersicht
    "ecy_attractive":    ("#1a7a3c", "#2ecc71"),   # ECY-Signal
    "ecy_neutral":       ("#b8860b", "#f0b429"),
    "ecy_cautious":      ("#c0562a", "#f0935a"),
    "gain_plain":        ("#008000", "#2ecc71"),   # Kurszeilen, Finanzdaten
    "loss_plain":        ("#ff0000", "#ff6b6b"),
    "gain_metrics":      ("#1a7a1a", "#2ecc71"),   # Kennzahlen im Portfolio-Vergleich

    # ── Flächen ───────────────────────────────────────────────────────────────
    "info_bg":           ("#ebf5fb", "#0d2a3d"),   # blaue Infobox
    "success_bg":        ("#eafaf1", "#0d2a1a"),   # grüne Box
    "crypto_bg":         ("#fdf2f8", "#2a0d25"),   # Risiko-Abschnitt Krypto
    "commodity_bg":      ("#fef9e7", "#2a2210"),   # Risiko-Abschnitt Rohstoffe
    "disclaimer_bg":     ("#fff8e1", "#2a2000"),
    "summary_bg":        ("#f8f9fa", "#1e2535"),
    "summary_border":    ("#dee2e6", "#2a3a50"),
    "table_header_bg":   ("#e8edf2", "#1a2d3d"),
    "html_header_bg":    ("#e0e0e0", "#313244"),   # Kopfzeile in HTML-Tabellen
    "calendar_header_bg": ("#f0f4f8", "#1a2d3d"),
    "card_bg":           ("#f0f4f8", "#1e2535"),
    "list_card_bg":      ("#f5f7fa", "#1e2535"),
    "list_card_border":  ("#d0d7de", "#3a4a6a"),
    "list_alt_bg":       ("#eef2f7", "#161d2b"),
    "list_sel_bg":       ("#dbeafe", "#1a4a6a"),
    "list_sel_text":     ("#1a1a1a", "#ffffff"),

    # ── Linien ────────────────────────────────────────────────────────────────
    "separator":         ("#dddddd", "#444444"),
    "separator_soft":    ("#eeeeee", "#3a4255"),
    "card_border":       ("#d0d0d0", "#3a4255"),

    # ── Listenzeilen (abwechselnd) → row_bg() ─────────────────────────────────
    "row_even":          ("#f8f9fa", "#1e2535"),
    "row_odd":           ("#ffffff", "#161d2b"),
    "row_import_even":   ("#f9f9f9", "#1e2535"),
    "row_import_odd":    ("#ffffff", "#161d2b"),
    "row_balance_even":  ("#ffffff", "#1e2535"),
    "row_balance_odd":   ("#f5f8fc", "#161d2b"),

    # ── Einzelne Fenster (Name = Fenster/Bereich) ─────────────────────────────
    "analyst_box_bg":     ("#f0f0f0", "#2a2a2a"),
    "company_box_bg":     ("#f5f5f5", "#2a2a2a"),
    "company_box_border": ("#cccccc", "#555555"),
    "company_desc_bg":    ("#f9f9f9", "#2a2a2a"),
    "db_info_bg":         ("#eafaf1", "#1a2f1a"),
    "admin_input_bg":     ("#f0f8ff", "#0d1f30"),
    "import_opt_bg":      ("#eaf4fb", "#0d2030"),
    "import_opt_border":  ("#aed6f1", "#1a4060"),
    "import_hint":        ("#155724", "#a8d8a8"),
    "import_warn_bg":     ("#fff8e1", "#2a2010"),
    "import_warn_border": ("#f0d080", "#5a4020"),
    "code_bg":            ("#f0f0f0", "#313244"),
    "code_text":          ("#333333", "#cdd6f4"),
    "overview_header_bg": ("#f0f0f0", "#2c3e50"),
    "overview_hover":     ("#2980b9", "#89b4fa"),
    "overview_sum_bg":    ("#ecf0f1", "#1a2533"),
    "merge_warn_bg":      ("#fff4e0", "#3a2a10"),
    "merge_warn_text":    ("#7a4a00", "#f5d08a"),
    "merge_warn_border":  ("#f0b060", "#8a6420"),
    "banner_bg":          ("#fff3cd", "#3a2800"),
    "banner_border":      ("#e6a817", "#a07000"),
    "banner_text":        ("#7d5a00", "#ffd166"),
    "metrics_border":     ("#ddddee", "#3a4255"),
    "matrix_muted":       ("#666666", "#cccccc"),
    "matrix_separator":   ("#dddddd", "#555555"),
    "note_border":        ("#dee2e6", "#3a4a6a"),
    "button_green_text":  ("#1e8449", "#27ae60"),
    "toc_text":           ("#2c3e50", "#89b4fa"),
    "toc_bg":             ("#dce8f5", "#1a3a5c"),
    "iban_bg":            ("#f0f7ff", "#0d2a3d"),
    "iban_border":        ("#2980b9", "#4a90d9"),
    "iban_text":          ("#1a3a5c", "#89b4fa"),
    "fx_result_text":     ("#1a5276", "#7fc8f0"),
    "fx_result_bg":       ("#eaf4fb", "#0d2a3d"),
    "tax_rule_bg":        ("#f0f4ff", "#0d2a3d"),
    "tax_rule_border":    ("#c0c8e8", "#1a4a6a"),
    "tax_rule_text":      ("#333344", "#cdd6f4"),
    "tax_sum_border":     ("#ddddee", "#2a3a4a"),
    "tax_muted":          ("#666666", "#999999"),
    "tax_info_text":      ("#444444", "#cdd6f4"),
    "wash_bg":            ("#fff3cd", "#2a2000"),
    "wash_border":        ("#e6a817", "#6a5000"),
    "wash_text":          ("#7d4800", "#f0c040"),
    "disclaimer_border":  ("#f0c040", "#6a5000"),
    "crisis_line":        ("#1565c0", "#4fc3f7"),
    "crisis_line_synth":  ("#4a8ab5", "#7ecfef"),
    "crisis_note_text":   ("#8b6914", "#f39c12"),
    "crisis_note_bg":     ("#fffbe6", "#2a2000"),
    "chart_empty_text":   ("#888888", "#777777"),
    "chart_empty_bg":     ("#ffffff", "#1e1e1e"),
    "mc_group_bg":        ("#2c3e50", "#34495e"),
    "mc_grid":            ("#c8ced6", "#6b7a8f"),
    "mc_head_bg":         ("#f0f2f5", "#2b3340"),
    "mc_head_text":       ("#2c3e50", "#e0e6ee"),
    "mc_gain":            ("#1a7a43", "#2ecc71"),
    "mc_loss":            ("#b03a2e", "#ff6b6b"),
    "scen_open_bg":       ("#e8f5e9", "#1a3a1a"),
    "scen_ok_bg":         ("#eafaf1", "#1a3a1a"),
    "scen_near_bg":       ("#fef9e7", "#3a2a00"),
    "scen_over_bg":       ("#fdecea", "#3a1a1a"),

    # ── Diagramme (matplotlib) ────────────────────────────────────────────────
    "chart_bg":          ("#ffffff", "#1e1e2e"),
    "chart_fg":          ("#2c3e50", "#cdd6f4"),
    "chart_grid":        ("#e0e0e0", "#333355"),
}

# Farbsätze für Fenster mit eigenem Stil → palette()
_PALETTES = {
    "etf": {
        "bg":          ("#f8f9fa", "#1e1e2e"),
        "card":        ("#ffffff", "#2a2a3e"),
        "border":      ("#dee2e6", "#3a3a5c"),
        "text":        ("#212529", "#cdd6f4"),
        "text_dim":    ("#6c757d", "#a6adc8"),
        "accent":      ("#0d6efd", "#89b4fa"),
        "header_bg":   ("#e9ecef", "#313244"),
        "row_alt":     ("#f8f9fa", "#252535"),
        "bar_fill":    ("#0d6efd", "#89b4fa"),
        "bar_bg":      ("#dee2e6", "#3a3a5c"),
        "tag_etf_bg":  ("#cfe2ff", "#1e3a5f"),
        "tag_etf_fg":  ("#084298", "#89b4fa"),
        "tag_mf_bg":   ("#d1e7dd", "#1e3f2e"),
        "tag_mf_fg":   ("#0a3622", "#a6e3a1"),
        "error_fg":    ("#842029", "#f38ba8"),
        "error_bg":    ("#f8d7da", "#3e1a1e"),
        "warn_fg":     ("#664d03", "#f9e2af"),
        "warn_bg":     ("#fff3cd", "#3e2e0a"),
        "gain":        ("#198754", "#a6e3a1"),
        "loss":        ("#dc3545", "#f38ba8"),
    },
    "assessment": {
        "section_bg":  ("#f8f9fa", "#252d25"),
        "section_alt": ("#f8f9fa", "#25252d"),
        "action_bg":   ("#fef9e7", "#2d2d14"),
        "border":      ("#d0d8e0", "#484848"),
        "title":       ("#1a2a3a", "#e8f4e8"),
        "body":        ("#243040", "#d0dcd0"),
        "subtext":     ("#4a5a6a", "#a0b4a0"),
        "ov_sub":      ("#606878", "#909090"),
    },
    "stars": {
        "text":        ("#2c3e50", "#e0e0e0"),
        "bg":          ("#fffdf0", "#1e2a1e"),
        "border":      ("#e0d060", "#3a5040"),
    },
    "extended": {
        "text":        ("#2c3e50", "#d8e0e8"),
        "bg":          ("#f4f7fb", "#1a2030"),
        "border":      ("#c0cfe0", "#2e4060"),
        "subtitle":    ("#4a5568", "#a0aabb"),
    },
}

# Monte-Carlo-Ergebnistabellen: Zeilen Startwert, P10, P25, P50, P75, P90
_MC_ROWS = (
    ("#f8f9fa", "#fdecea", "#fef5ec", "#eaf6fb", "#eafaf1", "#d5f5e3"),
    ("#1e2a35", "#2d1515", "#2d1f0a", "#0d2030", "#0d2a1a", "#0a2015"),
)


# Dunkle Schriftfarben in fertigen HTML-Texten (Übersetzungen) → helle Variante
_HTML_DARK = {
    "#666": "#aaaaaa", "#555": "#aaaaaa", "gray": "#aaaaaa",
    "green": "#2ecc71", "#1e8449": "#2ecc71", "red": "#ff6b6b", "#e74c3c": "#ff6b6b",
    "#2980b9": "#74b9ff", "#8e44ad": "#c39bd3",
}


def is_dark() -> bool:
    """True, wenn die App gerade dunkel dargestellt wird."""
    return QApplication.palette().color(QPalette.ColorRole.Window).lightness() < 128


def color(name: str, dark: bool | None = None) -> str:
    """Farbe nach Bedeutung, passend zum aktuellen Modus.

    `dark` nur angeben, wenn der Modus schon feststeht (z.B. Zeichenfunktionen,
    die ihn als Parameter erhalten).
    """
    return _COLORS[name][is_dark() if dark is None else bool(dark)]


def palette(name: str, dark: bool | None = None) -> dict[str, str]:
    """Kompletter Farbsatz eines Fensters, z.B. palette("etf")["bg"]."""
    i = is_dark() if dark is None else bool(dark)
    return {key: pair[i] for key, pair in _PALETTES[name].items()}


def row_bg(index: int, kind: str = "row", dark: bool | None = None) -> str:
    """Hintergrund für abwechselnd gefärbte Zeilen.

    kind: "row" (Standard), "row_import" (Import-Vorschau) oder
    "row_balance" (AI-Balance, Rebalancing).
    """
    return color(f"{kind}_{'odd' if index % 2 else 'even'}", dark)


def chart_colors(dark: bool | None = None) -> tuple[str, str, str]:
    """(Hintergrund, Schrift, Gitter) für matplotlib-Diagramme."""
    return tuple(color(n, dark) for n in ("chart_bg", "chart_fg", "chart_grid"))


def mc_row_colors(dark: bool | None = None) -> list[str]:
    """Zeilenfarben der Monte-Carlo-Ergebnistabellen."""
    return list(_MC_ROWS[is_dark() if dark is None else bool(dark)])


def html(text: str, dark: bool | None = None) -> str:
    """Macht dunkle Schriftfarben in fertigem HTML (z.B. TR-Texte) im Dark Mode
    lesbar. Nur für Text auf dunklem Grund; im hellen Modus unverändert."""
    if not (is_dark() if dark is None else dark):
        return text
    return re.sub(r"(?<![-\w])color:\s*(#[0-9a-fA-F]{3,6}|[a-z]+)\b",
                  lambda m: f"color:{_HTML_DARK.get(m[1].lower(), m[1])}", text)


def on_light_css() -> str:
    """Stylesheet-Zusatz für Text ohne eigene Farbe auf einer immer hellen Karte
    (Lade-Anzeigen): im Dark Mode dunkle statt weisse Schrift."""
    return "color:#2c3e50;" if is_dark() else ""
