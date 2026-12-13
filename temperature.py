"""Convert temperatures between Celsius, Fahrenheit and kelvin."""


def celsius_to_fahrenheit(celsius):
    """
    >>> celsius_to_fahrenheit(100)
    212.0
    """
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """
    >>> fahrenheit_to_celsius(212)
    100.0
    """
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """
    >>> celsius_to_kelvin(25)
    298.15
    """
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """
    >>> kelvin_to_celsius(273.15)
    0.0
    """
    return kelvin - 273.15
