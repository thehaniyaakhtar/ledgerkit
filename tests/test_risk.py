import pytest

from ledgerkit.risk import historical_var, max_drawdown


def test_var_95_on_100_returns():
    returns = [i / 1000 for i in range(-50, 50)]  # -5.0% .. +4.9%
    assert historical_var(returns, 0.95) == 0.046


def test_var_99_on_100_returns():
    returns = [i / 1000 for i in range(-50, 50)]
    assert historical_var(returns, 0.99) == 0.05


def test_var_rejects_bad_confidence():
    with pytest.raises(ValueError):
        historical_var([0.01], 1.5)


def test_max_drawdown():
    assert max_drawdown([100, 120, 90, 130, 65]) == 0.5
