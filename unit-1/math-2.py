"""Use the math module for roots, powers, factors, and trigonometry.

Definitions
    The square root is the non-negative number whose square equals the input.
    A factorial multiplies the positive integers up to the given integer,
    with 0! defined as 1.
    GCD is the greatest common divisor, and LCM is the least common multiple.
    A base-10 logarithm gives the exponent that produces a value from 10.
    Sine and cosine relate an angle to side ratios in a right triangle.

Use cases
    Reduce fractions with GCD, find when schedules overlap with LCM, or use
    sine and cosine to work out distances from an angle.
"""

import math


def main():
    """Calculate values using selected functions and constants from math."""
    x = 25
    a = 12
    b = 18

    print("Square root:", math.sqrt(x))  # sqrt() finds a number that produces x when squared.
    print("Power:", math.pow(2, 3))  # pow() raises a number to an exponent.
    print("Factorial:", math.factorial(5))  # factorial() multiplies 5 * 4 * 3 * 2 * 1.

    print("GCD:", math.gcd(a, b))  # gcd() finds the largest shared divisor.
    print("LCM:", math.lcm(a, b))  # lcm() finds the smallest shared multiple.

    print("Logarithm:", math.log10(100))  # log10() calculates a base-10 logarithm.
    print("Ceiling:", math.ceil(3.2))  # ceil() rounds up.
    print("Floor:", math.floor(3.8))  # floor() rounds down.

    # Python's trigonometric functions take radians, so convert 30 degrees first.
    angle = math.radians(30)

    print("Sine:", round(math.sin(angle), 2))
    print("Cosine:", round(math.cos(angle), 2))

    # Pi is the ratio of a circle's circumference to its diameter.
    print("PI:", math.pi)


if __name__ == "__main__":
    main()
