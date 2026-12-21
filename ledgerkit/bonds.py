"""Fixed-rate bond arithmetic."""

from datetime import date

from .daycount import year_fraction


def accrued_interest(face: float, coupon_rate: float, last_coupon: date, settlement: date,
                     convention: str = "ACT/365F") -> float:
    """Interest earned since the last coupon date, owed by the buyer to the seller."""
    if face <= 0:
        raise ValueError("face value must be positive")
    return round(face * coupon_rate * year_fraction(last_coupon, settlement, convention), 2)


def dirty_price(clean_price: float, accrued: float) -> float:
    """Invoice price = quoted (clean) price + accrued interest."""
    return round(clean_price + accrued, 2)


def current_yield(face: float, coupon_rate: float, price: float) -> float:
    if price <= 0:
        raise ValueError("price must be positive")
    return round(face * coupon_rate / price, 6)
