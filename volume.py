"""Convert volumes between litres, millilitres and US gallons."""

LITRES_PER_US_GALLON = 3.785411784


def litres_to_millilitres(litres):
    """
    >>> litres_to_millilitres(1.25)
    1250.0
    """
    return litres * 1000


def millilitres_to_litres(millilitres):
    """
    >>> millilitres_to_litres(1250)
    1.25
    """
    return millilitres / 1000


def us_gallons_to_litres(gallons):
    """
    >>> us_gallons_to_litres(1)
    3.785411784
    """
    return gallons * LITRES_PER_US_GALLON


def litres_to_us_gallons(litres):
    """
    >>> litres_to_us_gallons(3.785411784)
    1.0
    """
    return litres / LITRES_PER_US_GALLON
