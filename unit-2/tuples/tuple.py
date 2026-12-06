"""Group, access, and unpack values with tuples.

Definitions
    A tuple is an ordered sequence whose item references are fixed after it
    is created. Packing combines values into one tuple. Unpacking assigns its
    items to separate names. A one-item tuple needs a trailing comma.

Use cases
    Group related values such as a student's name, age, and marks, or return
    coordinates together from a function.
"""


def main():
    """Create tuples, access items, combine sequences, and unpack a student record."""
    numbers = (10, 20, 30)
    mixed = (10, "Python", True)
    empty = ()

    print(numbers)
    print(mixed)
    print(empty)

    single_value = (10,)
    not_a_tuple = (10)
    print(type(not_a_tuple))  # Parentheses alone do not create a tuple.
    print(type(single_value))  # A trailing comma creates a one-item tuple.

    # Indexing selects one item. Slicing selects a range up to the excluded stop.
    numbers = (10, 20, 30, 40, 50)

    print(numbers[0])  # Indexing starts at zero.
    print(numbers[-1])  # A negative index starts at the end.
    print(numbers[1:4])  # Slicing returns positions 1, 2, and 3.

    a = (1, 2, 3)
    b = (4, 5)

    print(a + b)  # + joins tuples.
    print(a * 2)  # * repeats tuple items.
    print(2 in a)  # in checks for membership.

    numbers = (10, 20, 10, 30, 40)

    print(numbers.count(10))  # count() finds how many times 10 appears.
    print(numbers.index(30))  # index() finds the first position of 30.
    print(len(numbers))  # len() counts items.
    print(min(numbers))  # min() finds the smallest item.
    print(max(numbers))  # max() finds the largest item.
    print(sum(numbers))  # sum() adds all numeric items.

    # The fields unpack in the same order they were packed.
    student = "Alex", 21, 90
    name, age, marks = student

    print(name)
    print(age)
    print(marks)


if __name__ == "__main__":
    main()
