"""Convert speeds between metres per second, kilometres per hour and miles per hour."""

KILOMETRES_PER_MILE = 1.609344


def metres_per_second_to_kilometres_per_hour(metres_per_second):
    """
    >>> metres_per_second_to_kilometres_per_hour(10)
    36.0
    """
    return metres_per_second * 3.6


def kilometres_per_hour_to_metres_per_second(kilometres_per_hour):
    """
    >>> kilometres_per_hour_to_metres_per_second(36)
    10.0
    """
    return kilometres_per_hour / 3.6


def miles_per_hour_to_kilometres_per_hour(miles_per_hour):
    """
    >>> miles_per_hour_to_kilometres_per_hour(1)
    1.609344
    """
    return miles_per_hour * KILOMETRES_PER_MILE


def kilometres_per_hour_to_miles_per_hour(kilometres_per_hour):
    """
    >>> kilometres_per_hour_to_miles_per_hour(1.609344)
    1.0
    """
    return kilometres_per_hour / KILOMETRES_PER_MILE
