"""Examples of variables, types, membership, identity, and conversion."""


def main():
    """Run this lesson's examples when the file is executed directly."""
    # Values can be stored in variables and unpacked from a sequence.
    first = 10
    second = 20
    print(first, second)
    first, second = second, first  # Swap the values.
    print(first, second)

    x, y, z = 10, 20, 30
    print(x, y, z)

    # type() returns the class of a value.
    print(type(x))  # int: a whole number.
    print(type(y))  # int: a whole number.
    complex_number = 2 + 4j
    print(complex_number, type(complex_number))  # complex: a real and imaginary part.

    numbers = [10, 20, 30, 40]
    print(20 in numbers)  # Membership: True because 20 exists.
    print(50 not in numbers)  # Membership: True because 50 does not exist.

    name = "Python"
    print("Py" in name)  # Membership works for text substrings too.

    # == compares values, while is compares whether both names refer to the same object.
    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    list_c = list_a
    print(list_a == list_b)
    print(list_a is list_b)
    print(list_a is list_c)

    # Conversion functions change a value from one basic type to another.
    print(int("25"))  # Converts text to an integer.
    print(float("3.14"))  # Converts text to a decimal number.
    print(str(10))  # Converts a number to text.
    print(int(9.9))  # Converts by removing the decimal portion.
    print(bool(0))  # Zero is False.
    print(list("ABC"))  # list() turns text characters into list items.


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
