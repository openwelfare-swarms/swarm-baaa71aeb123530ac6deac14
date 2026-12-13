"""Run the doctests of durations.py and durations_hours.py."""

import doctest
import sys

import durations
import durations_hours


def main():
    failed = 0
    for module in (durations, durations_hours):
        result = doctest.testmod(module)
        print(f"{module.__name__}: {result.attempted} run, {result.failed} failed")
        failed += result.failed
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
