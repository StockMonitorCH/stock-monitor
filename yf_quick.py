"""
yf_quick.py – Ersatz für yfinance ``Ticker.fast_info``
=======================================================
``fast_info`` gilt ab yfinance 1.9.0 als veraltet und wird entfernt. Der von
yfinance vorgeschlagene Ersatz ``Ticker.info`` braucht pro Symbol mehrere
Abfragen und ist damit deutlich langsamer.

``quick_info(ticker)`` liest stattdessen die Kopfdaten der Kursabfrage
(``get_history_metadata``, eine einzige Abfrage) und bietet dieselbe
Schnittstelle wie bisher ``fast_info``:

    fi = quick_info(yf.Ticker("AAPL"))
    fi.last_price, fi.currency, fi.previous_close
    fi.get("lastPrice"), getattr(fi, "currency", "USD")

Fehlende Werte ergeben ``None`` (bei ``get`` den Standardwert), so wie bisher.
"""

import math

# Attributnamen (snake_case wie fast_info, camelCase wie fast_info.get / info)
_ALIASES = {
    "last_price": "last_price", "lastPrice": "last_price",
    "regularMarketPrice": "last_price", "currentPrice": "last_price",
    "previous_close": "previous_close", "previousClose": "previous_close",
    "regularMarketPreviousClose": "previous_close",
    "currency": "currency",
    "year_high": "year_high", "yearHigh": "year_high", "fiftyTwoWeekHigh": "year_high",
    "year_low": "year_low", "yearLow": "year_low", "fiftyTwoWeekLow": "year_low",
    "day_high": "day_high", "dayHigh": "day_high", "regularMarketDayHigh": "day_high",
    "day_low": "day_low", "dayLow": "day_low", "regularMarketDayLow": "day_low",
    "last_volume": "last_volume", "lastVolume": "last_volume",
    "regularMarketVolume": "last_volume",
    "exchange": "exchange", "timezone": "timezone",
    "quote_type": "quote_type", "quoteType": "quote_type",
    "long_name": "long_name", "longName": "long_name",
    "short_name": "short_name", "shortName": "short_name",
}

# Feld in den Kopfdaten der Kursabfrage
_META_KEYS = {
    "last_price": "regularMarketPrice",
    "currency": "currency",
    "year_high": "fiftyTwoWeekHigh",
    "year_low": "fiftyTwoWeekLow",
    "day_high": "regularMarketDayHigh",
    "day_low": "regularMarketDayLow",
    "last_volume": "regularMarketVolume",
    "exchange": "exchangeName",
    "timezone": "exchangeTimezoneName",
    "quote_type": "instrumentType",
    "long_name": "longName",
    "short_name": "shortName",
}


def _num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(f) else f


class QuickInfo:
    """Verhält sich wie das frühere ``fast_info`` (Attribute und ``get``)."""

    def __init__(self, ticker):
        self._t = ticker
        self._meta = None
        self._closes = None

    def _metadata(self) -> dict:
        if self._meta is None:
            try:
                self._meta = dict(self._t.get_history_metadata() or {})
            except Exception:
                self._meta = {}
        return self._meta

    def _daily_closes(self):
        if self._closes is None:
            try:
                h = self._t.history(period="5d", interval="1d")
                self._closes = [c for c in (_num(x) for x in h["Close"]) if c]
            except Exception:
                self._closes = []
        return self._closes

    def _value(self, key):
        if key == "previous_close":
            closes = self._daily_closes()
            return closes[-2] if len(closes) >= 2 else None
        v = self._metadata().get(_META_KEYS[key])
        if key == "last_price":
            v = _num(v)
            if not v:
                closes = self._daily_closes()
                v = closes[-1] if closes else None
        elif key in ("year_high", "year_low", "day_high", "day_low", "last_volume"):
            v = _num(v)
        return v

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        key = _ALIASES.get(name)
        if key is None:
            raise AttributeError(name)
        return self._value(key)

    def get(self, name, default=None):
        key = _ALIASES.get(name)
        if key is None:
            return default
        v = self._value(key)
        return default if v is None else v

    def __getitem__(self, name):
        key = _ALIASES.get(name)
        if key is None:
            raise KeyError(name)
        return self._value(key)


def quick_info(ticker) -> QuickInfo:
    """Kurs, Währung usw. eines ``yf.Ticker`` – Ersatz für ``ticker.fast_info``."""
    return QuickInfo(ticker)
