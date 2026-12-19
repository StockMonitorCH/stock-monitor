"""
analyst_data.py – Analysten-Einstufung für Stock Monitor
=========================================================
Yahoo liefert neben der fertigen Einstufung (``recommendationKey``) auch die
Verteilung der Analysten-Stimmen. Beides widerspricht sich manchmal, deshalb
berechnet die App die Einstufung selbst aus der Verteilung (gleiche Formel wie
in Chart Monitor). Ampel, Aktienbewertung und AI-Balance nutzen nur diese Datei,
damit überall dieselbe Einstufung steht.

Durchschnitt: 1 = Stark kaufen … 5 = Stark verkaufen.
"""

from dataclasses import dataclass

# Reihenfolge der Verteilung: (stark kaufen, kaufen, halten, verkaufen, stark verkaufen)
KEYS = ("strong_buy", "buy", "hold", "sell", "strong_sell")
_FIELDS = ("strongBuy", "buy", "hold", "sell", "strongSell")

# Yahoos eigene Skala: strong_buy, buy, hold, underperform, sell
_YAHOO_KEYS = {
    "strong_buy": "strong_buy", "strongbuy": "strong_buy",
    "buy": "buy", "outperform": "buy",
    "hold": "hold", "neutral": "hold",
    "underperform": "sell",
    "sell": "strong_sell", "strong_sell": "strong_sell", "strongsell": "strong_sell",
}


@dataclass(frozen=True)
class AnalystRating:
    key: str                      # einer aus KEYS oder "none"
    total: int                    # Anzahl Analysten
    counts: tuple | None = None   # Verteilung heute
    previous: tuple | None = None  # Verteilung vor 3 Monaten


def mean(counts) -> float | None:
    """Durchschnittliche Einstufung 1 … 5 oder None ohne Stimmen."""
    total = sum(counts) if counts else 0
    if total <= 0:
        return None
    return sum((i + 1) * n for i, n in enumerate(counts)) / total


def key_from_counts(counts) -> str:
    m = mean(counts)
    if m is None:
        return "none"
    for limit, key in zip((1.5, 2.5, 3.5, 4.5), KEYS):
        if m <= limit:
            return key
    return "strong_sell"


def counts_from(record) -> tuple | None:
    """Verteilung aus einem Yahoo- oder Finnhub-Eintrag; None wenn leer."""
    def _n(v):
        try:
            return max(0, int(v))
        except (TypeError, ValueError, OverflowError):
            return 0          # fehlt, None oder NaN
    counts = tuple(_n(record.get(f)) for f in _FIELDS)
    return counts if sum(counts) > 0 else None


def rating_from_counts(counts, previous=None) -> AnalystRating:
    return AnalystRating(key_from_counts(counts), sum(counts), counts, previous)


def load_rating(ticker, info) -> AnalystRating:
    """Einstufung für einen yfinance-Ticker; ``info`` = bereits geladenes ticker.info.

    Eine zusätzliche Yahoo-Abfrage (nur bei Aktien). Ohne Verteilung gilt Yahoos
    eigene Einstufung.
    """
    yahoo = AnalystRating(
        _YAHOO_KEYS.get(str(info.get("recommendationKey") or "").lower(), "none"),
        info.get("numberOfAnalystOpinions") or 0,
    )
    if (info.get("quoteType") or "EQUITY") != "EQUITY":
        return yahoo          # ETF, Krypto, Rohstoffe: keine Analysten
    try:
        table = ticker.recommendations_summary
        if table is None or table.empty:
            return yahoo
        periods = {r.get("period"): counts_from(r) for r in table.to_dict("records")}
    except Exception:
        return yahoo
    current = periods.get("0m")
    if not current:
        return yahoo
    return rating_from_counts(current, periods.get("-3m"))
