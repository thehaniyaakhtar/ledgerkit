from datetime import date

import pytest

from ledgerkit.daycount import year_fraction


def test_act_360_quarter():
    assert year_fraction(date(2026, 1, 1), date(2026, 4, 1), "ACT/360") == 90 / 360


def test_act_365f_half_year():
    assert year_fraction(date(2026, 1, 1), date(2026, 7, 2), "ACT/365F") == 182 / 365


def test_30_360_full_year():
    assert year_fraction(date(2026, 3, 15), date(2027, 3, 15), "30/360") == 1.0


def test_unknown_convention():
    with pytest.raises(ValueError):
        year_fraction(date(2026, 1, 1), date(2026, 2, 1), "ACT/ACT")
