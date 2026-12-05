"""Examples of square roots, powers, factors, logs, and trigonometry."""

import math


def main():
    """Run this lesson's examples when the file is executed directly."""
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

    angle = math.radians(30)

    print("Sine:", round(math.sin(angle), 2))  # sin() calculates sine for an angle in radians.
    print("Cosine:", round(math.cos(angle), 2))  # cos() calculates cosine for an angle in radians.

    print("PI:", math.pi)  # math.pi stores the value of pi.


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
