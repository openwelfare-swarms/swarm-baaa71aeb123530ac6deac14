"""Convert masses between grams, kilograms, pounds and ounces."""

KILOGRAMS_PER_POUND = 0.45359237
GRAMS_PER_OUNCE = 28.349523125


def grams_to_kilograms(grams):
    """
    >>> grams_to_kilograms(1250)
    1.25
    """
    return grams / 1000


def kilograms_to_grams(kilograms):
    """
    >>> kilograms_to_grams(1.25)
    1250.0
    """
    return kilograms * 1000


def kilograms_to_pounds(kilograms):
    """
    >>> kilograms_to_pounds(0.45359237)
    1.0
    """
    return kilograms / KILOGRAMS_PER_POUND


def pounds_to_kilograms(pounds):
    """
    >>> pounds_to_kilograms(1)
    0.45359237
    """
    return pounds * KILOGRAMS_PER_POUND


def grams_to_ounces(grams):
    """
    >>> grams_to_ounces(28.349523125)
    1.0
    """
    return grams / GRAMS_PER_OUNCE


def ounces_to_grams(ounces):
    """
    >>> ounces_to_grams(16)
    453.59237
    """
    return ounces * GRAMS_PER_OUNCE
