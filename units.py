"""Convert distances between metres and kilometres."""


def metres_to_kilometres(metres):
    """
    >>> metres_to_kilometres(1250)
    1.25
    """
    return metres / 1000


def kilometres_to_metres(kilometres):
    """
    >>> kilometres_to_metres(1.25)
    1250.0
    """
    return kilometres * 1000
