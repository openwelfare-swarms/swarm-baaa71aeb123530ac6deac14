"""Convert durations between hours and days."""


def hours_to_days(hours):
    """
    >>> hours_to_days(36)
    1.5
    """
    return hours / 24


def days_to_hours(days):
    """
    >>> days_to_hours(1.5)
    36.0
    """
    return days * 24
