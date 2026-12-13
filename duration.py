"""Convert durations between seconds, minutes and hours."""


def seconds_to_minutes(seconds):
    """
    >>> seconds_to_minutes(90)
    1.5
    """
    return seconds / 60


def minutes_to_seconds(minutes):
    """
    >>> minutes_to_seconds(1.5)
    90.0
    """
    return minutes * 60.0


def minutes_to_hours(minutes):
    """
    >>> minutes_to_hours(150)
    2.5
    """
    return minutes / 60


def hours_to_minutes(hours):
    """
    >>> hours_to_minutes(2.5)
    150.0
    """
    return hours * 60.0
