"""Read, update, and copy Python lists.

Definitions
    A list is an ordered, mutable collection. An index selects one item, and
    a slice selects a range of items using start, stop, and any step. An alias
    is another name for the same object. A shallow copy creates a new outer
    list with shared items. A deep copy also copies nested mutable objects.

Use cases
    Manage a changing list of names, take a subset of records, or copy a
    nested list before editing it independently.
"""

import copy


def main():
    """Show list operations and compare aliasing, shallow copies, and deep copies."""
    numbers = [10, 20, 30, 40]
    names = ["John", "Alice", "Bob", "Eve"]

    print(numbers[0])  # First item.
    print(names[1])  # Second item.
    print(numbers[-1])  # Last item.
    print(numbers[::2])  # Take every second item.
    print(numbers[::-1])  # Reverse the list.
    numbers.append(50)  # Add one item at the end.
    print(numbers)
    numbers.extend([60, 70])  # extend() adds every item from another list.
    print(numbers)
    numbers.insert(1, 0)  # Insert the value 0 at index 1.
    print(numbers)
    numbers.remove(0)  # remove() deletes the first matching value.
    print(numbers)
    removed = numbers.pop()
    print("Popped:", removed)  # pop() removes and returns the final item.
    print("List:", numbers)

    # Both names refer to the same list, so either name shows the appended item.
    a = [10, 20, 30]
    b = a
    b.append(40)
    print(a)
    print(b)

    # All three approaches create separate outer lists.
    a = [10, 20, 30]
    b = a.copy()
    c = a[:]
    d = list(a)  # list() builds a new outer list from the existing items.
    b.append(40)
    print(a)
    print(b)
    print(c)
    print(d)

    # deepcopy() copies the inner lists, so editing b[0] leaves a[0] intact.
    a = [[1, 2], [3, 4]]
    b = copy.deepcopy(a)
    b[0][0] = 100
    print(a)
    print(b)


if __name__ == "__main__":
    main()
