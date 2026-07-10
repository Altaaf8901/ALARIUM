from decimal import Decimal

from alarium.portfolio.kelly import fractional_kelly, full_kelly_fraction


def test_full_kelly_positive_edge() -> None:
    fraction = full_kelly_fraction(Decimal("0.55"), Decimal("1.91"))
    assert Decimal("0.055") < fraction < Decimal("0.056")


def test_full_kelly_clamps_negative_edge_to_zero() -> None:
    assert full_kelly_fraction(Decimal("0.40"), Decimal("2.00")) == 0


def test_fractional_kelly() -> None:
    full = full_kelly_fraction(Decimal("0.55"), Decimal("1.91"))
    assert fractional_kelly(Decimal("0.55"), Decimal("1.91"), Decimal("0.10")) == (
        full * Decimal("0.10")
    )
