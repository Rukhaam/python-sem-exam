"""Examples of rounding and basic math functions."""

import math


def main():
    """Run this lesson's examples when the file is executed directly."""
    x = 3.7865

    print(round(x))  # round() rounds to the nearest whole number.
    print(round(x, 2))  # The second argument limits the decimal places.
    print(math.floor(x))  # floor() always rounds down.
    print(math.ceil(x))  # ceil() always rounds up.
    print(math.trunc(x))  # trunc() removes the decimal portion.

    print(round(2.5))  # Python may return an even whole number when values are tied.
    print(round(3.5))
    print(round(4.5))


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
