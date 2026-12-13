"""Convert distances between miles and kilometres."""

KM_PER_MILE = 1.609344


def miles_to_km(miles):
    """
    >>> miles_to_km(10)
    16.09344
    """
    return miles * KM_PER_MILE


def km_to_miles(km):
    """
    >>> km_to_miles(16.09344)
    10.0
    """
    return km / KM_PER_MILE
