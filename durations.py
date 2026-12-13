"""Convert durations between seconds and minutes."""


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
    return minutes * 60
