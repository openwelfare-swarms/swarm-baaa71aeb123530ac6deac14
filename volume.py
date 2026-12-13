"""Convert volumes between litres and millilitres."""


def litres_to_millilitres(litres):
    """Convert litres to millilitres.

    >>> litres_to_millilitres(1.25)
    1250.0
    """
    return litres * 1000


def millilitres_to_litres(millilitres):
    """Convert millilitres to litres.

    >>> millilitres_to_litres(750)
    0.75
    """
    return millilitres / 1000
