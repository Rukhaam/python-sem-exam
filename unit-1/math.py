"""Compare round, floor, ceiling, and truncation.

Definitions
    Rounding chooses the nearest value at the requested precision. Floor is
    the greatest integer at or below the value. Ceiling is the smallest
    integer at or above it. Truncation removes the fractional part by moving
    toward zero.

Use cases
    Display measurements at a fixed precision, count complete batches with
    floor, or find how many containers are needed with ceiling.
"""

import math


def main():
    """Compare rounding operations on one value, then examine exact halfway ties."""
    x = 3.7865

    print(round(x))  # round() rounds to the nearest whole number.
    print(round(x, 2))  # Round to two decimal places.
    print(math.floor(x))
    print(math.ceil(x))
    print(math.trunc(x))

    # When rounding to an integer, an exact halfway tie goes to the even integer.
    print(round(2.5))
    print(round(3.5))
    print(round(4.5))


if __name__ == "__main__":
    main()
