"""Temperature conversions between Celsius, Fahrenheit and Kelvin."""


def c_to_k(celsius):
    """Convert degrees Celsius to kelvin.

    >>> c_to_k(0)
    273.15
    >>> c_to_k(-273.15)
    0.0
    >>> c_to_k(100)
    373.15
    """
    return celsius + 273.15
