"""Convert durations to and from hours."""


def minutes_to_hours(minutes):
    """
    >>> minutes_to_hours(90)
    1.5
    """
    return minutes / 60


def hours_to_minutes(hours):
    """
    >>> hours_to_minutes(1.5)
    90.0
    """
    return hours * 60


def seconds_to_hours(seconds):
    """
    >>> seconds_to_hours(5400)
    1.5
    """
    return seconds / 3600


def hours_to_seconds(hours):
    """
    >>> hours_to_seconds(1.5)
    5400.0
    """
    return hours * 3600
