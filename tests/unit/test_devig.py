from decimal import Decimal

import pytest

from alarium.markets.devig import implied_probability, overround, remove_vig_proportional


def test_implied_probability() -> None:
    assert implied_probability(Decimal("2.00")) == Decimal("0.5")


def test_remove_vig_proportional_balanced_market() -> None:
    result = remove_vig_proportional({"home": Decimal("1.91"), "away": Decimal("1.91")})
    assert result["home"] == pytest.approx(Decimal("0.5"))
    assert result["away"] == pytest.approx(Decimal("0.5"))


def test_overround_is_positive_for_standard_two_way_price() -> None:
    assert overround({"a": Decimal("1.91"), "b": Decimal("1.91")}) > 0
