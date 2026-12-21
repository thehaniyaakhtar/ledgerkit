"""Currency conversion using rates quoted as units of currency per 1 USD."""


def convert(amount: float, from_ccy: str, to_ccy: str, usd_rates: dict[str, float]) -> float:
    """Convert via USD. usd_rates maps currency -> units per USD (USD itself is 1.0)."""
    rates = {"USD": 1.0, **usd_rates}
    for ccy in (from_ccy, to_ccy):
        if ccy not in rates:
            raise KeyError(f"no rate for {ccy}")
    usd = amount * rates[from_ccy]
    return round(usd * rates[to_ccy], 2)


def cross_rate(base: str, quote: str, usd_rates: dict[str, float]) -> float:
    """Units of `quote` per 1 unit of `base`."""
    return round(convert(1_000_000, base, quote, usd_rates) / 1_000_000, 6)
