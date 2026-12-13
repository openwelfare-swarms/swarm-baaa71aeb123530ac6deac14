"""Feet and metres conversions."""

METRES_PER_FOOT = 0.3048


def feet_to_metres(feet):
    """Convert feet to metres.

    >>> feet_to_metres(10)
    3.048
    """
    return feet * METRES_PER_FOOT


def metres_to_feet(metres):
    """Convert metres to feet.

    >>> metres_to_feet(3.048)
    10.0
    """
    return metres / METRES_PER_FOOT
