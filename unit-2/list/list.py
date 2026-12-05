"""Examples of list indexing and copy behavior."""

import copy


def main():
    """Run this lesson's examples when the file is executed directly."""
    numbers = [10, 20, 30, 40]
    names = ["John", "Alice", "Bob", "Eve"]

    print(numbers[0])  # First item.
    print(names[1])  # Second item.
    print(numbers[-1])  # Last item.
    print(numbers[::2])  # Take every second item.
    print(numbers[::-1])  # Reverse the list.
    numbers.append(50)
    print(numbers)  # append() adds one item at the end.
    numbers.extend([60, 70])  # extend() adds every item from another list.
    print(numbers)
    numbers.insert(1, 0)
    print(numbers)  # insert() places an item at a chosen index.
    numbers.remove(0)  # remove() deletes the first matching value.
    print(numbers)
    removed = numbers.pop()
    print("Popped:", removed)  # pop() removes and returns the final item.
    print("List:", numbers)

    # Reference: both names point to the same list object.
    a = [10, 20, 30]
    b = a
    b.append(40)
    print(a)
    print(b)

    # Shallow copy: copy() and slicing create separate outer lists.
    a = [10, 20, 30]
    b = a.copy()
    c = a[:]
    d = list(a)  # list() builds a new outer list from the existing items.
    b.append(40)
    print(a)
    print(b)
    print(c)
    print(d)

    # Deep copy: deepcopy() also copies nested objects.
    a = [[1, 2], [3, 4]]
    b = copy.deepcopy(a)
    b[0][0] = 100
    print(a)
    print(b)


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
