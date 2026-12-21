import pytest

from ledgerkit.fx import convert, cross_rate

RATES = {"EUR": 0.92, "GBP": 0.79, "INR": 83.0, "JPY": 150.0}


def test_usd_to_inr():
    assert convert(100, "USD", "INR", RATES) == 8300.0


def test_eur_to_usd():
    assert convert(92, "EUR", "USD", RATES) == 100.0


def test_gbp_to_jpy_cross():
    assert convert(79, "GBP", "JPY", RATES) == 15000.0


def test_cross_rate_eur_gbp():
    assert cross_rate("EUR", "GBP", RATES) == pytest.approx(0.858696, abs=1e-6)


def test_unknown_currency():
    with pytest.raises(KeyError):
        convert(1, "USD", "XYZ", RATES)
