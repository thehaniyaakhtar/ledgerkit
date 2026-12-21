"""Return calculations."""

import statistics


def simple_returns(prices: list[float]) -> list[float]:
    return [round(prices[i] / prices[i - 1] - 1, 6) for i in range(1, len(prices))]


def cumulative_return(returns: list[float]) -> float:
    total = 1.0
    for r in returns:
        total *= 1 + r
    return round(total - 1, 6)


def annualized_volatility(returns: list[float], periods_per_year: int = 252) -> float:
    if len(returns) < 2:
        raise ValueError("need at least two returns")
    return round(statistics.stdev(returns) * periods_per_year ** 0.5, 6)
