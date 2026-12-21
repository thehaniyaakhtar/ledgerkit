"""Risk measures on a series of periodic returns."""

import math


def historical_var(returns: list[float], confidence: float = 0.95) -> float:
    """Historical Value-at-Risk as a positive loss fraction.

    With 100 returns at 95% confidence, VaR is the 5th-worst return (sign flipped).
    """
    if not returns:
        raise ValueError("need at least one return")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1")
    ordered = sorted(returns)
    k = max(math.ceil(round(len(ordered) * (1 - confidence), 9)), 1)  # round: 100*(1-0.95) != 5.0 in floats
    return round(-ordered[k - 1], 6)


def max_drawdown(values: list[float]) -> float:
    peak, worst = values[0], 0.0
    for v in values:
        peak = max(peak, v)
        worst = max(worst, (peak - v) / peak)
    return round(worst, 6)
