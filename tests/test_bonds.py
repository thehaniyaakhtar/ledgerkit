from datetime import date

from ledgerkit.bonds import accrued_interest, current_yield, dirty_price


def test_accrued_interest_act_365f():
    # 5% coupon on 1,000,000 face, 73 days since the last coupon.
    assert accrued_interest(1_000_000, 0.05, date(2026, 1, 15), date(2026, 3, 29)) == 10000.0


def test_accrued_interest_30_360():
    assert accrued_interest(100_000, 0.04, date(2026, 1, 15), date(2026, 4, 15), "30/360") == 1000.0


def test_dirty_price():
    assert dirty_price(98.25, 1.38) == 99.63


def test_current_yield():
    assert current_yield(100, 0.06, 120) == 0.05
