from ledgerkit.returns import annualized_volatility, cumulative_return, simple_returns


def test_simple_returns():
    assert simple_returns([100, 110, 99]) == [0.1, -0.1]


def test_cumulative_return():
    assert cumulative_return([0.1, -0.1]) == -0.01


def test_volatility_of_constant_returns_is_zero():
    assert annualized_volatility([0.01, 0.01, 0.01]) == 0.0
