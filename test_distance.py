"""Run the doctests of distance_feet.py and distance_miles.py."""

import doctest
import sys

import distance_feet
import distance_miles


def main():
    failed = 0
    for module in (distance_feet, distance_miles):
        result = doctest.testmod(module)
        print(f"{module.__name__}: {result.attempted} run, {result.failed} failed")
        failed += result.failed
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
