"""Explore how Python names, compares, and converts values.

Definitions
    A variable is a name bound to an object. The object's type determines
    the operations it supports. Membership (in) checks for an item or
    substring. Equality (==) compares values, and identity (is) checks
    whether the names refer to the same object.

Use cases
    Convert text into a number for arithmetic, search a list or string, and
    check whether two names share a mutable object.
"""


def main():
    """Show assignment, unpacking, membership, identity, and type conversion."""
    # Assignment binds a name to a value.
    first = 10
    second = 20
    print(first, second)
    first, second = second, first  # Swap the values.
    print(first, second)

    x, y, z = 10, 20, 30  # Unpacking assigns the values in order.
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

    # These lists contain equal values. list_c also shares list_a's identity.
    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    list_c = list_a
    print(list_a == list_b)
    print(list_a is list_b)
    print(list_a is list_c)

    # Conversion functions produce a result of the requested type.
    print(int("25"))  # Converts text to an integer.
    print(float("3.14"))  # Converts text to a decimal number.
    print(str(10))  # Converts a number to text.
    print(int(9.9))  # Truncates the float toward zero.
    print(bool(0))  # Zero is False.
    print(list("ABC"))  # list() turns text characters into list items.


if __name__ == "__main__":
    main()
