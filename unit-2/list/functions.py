"""Apply common algorithms to lists and lists of lists.

Definitions
    An in-place operation modifies the supplied object. Linear search checks
    items in order. Binary search narrows a sorted list by halves. A sort key
    provides the value used to order each item. A matrix is a grid of values
    represented here by a list of rows.

Use cases
    Find an ID, rank students by marks, filter a collection, or process a grid
    one row at a time.
"""


def modify_in_place(numbers):
    """Append 40 and set the first element of the supplied list to 100."""
    # append() adds one item to the end of the existing list.
    numbers.append(40)
    numbers[0] = 100


def append_and_display(numbers):
    """Append 40 to the supplied list and display its contents."""
    numbers.append(40)
    print("Inside:", numbers)


def calculate_sum(numbers):
    """Add and return every number in a list."""
    total = 0
    for num in numbers:
        total += num
    return total


def get_even(numbers):
    """Return a new list containing only even numbers."""
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num)
    return result


def squares(n):
    """Return a list containing squares from 1 through n."""
    result = []
    for i in range(1, n + 1):
        result.append(i ** 2)
    return result


def linear_search(numbers, target):
    """Return the first index matching target, or -1 if it is absent."""
    # enumerate() gives each item together with its zero-based position.
    for index, number in enumerate(numbers):
        if number == target:
            return index
    return -1  # A negative result means the target was not found.


def binary_search(numbers, target):
    """Search an ascending list and return a matching index, or -1 if absent."""
    # Discard half the remaining search area after each comparison.
    low = 0
    high = len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def main():
    """Demonstrate mutation, filtering, searching, sorting, and matrix traversal."""
    values = [10, 20, 30]
    modify_in_place(values)
    print(values)

    values = [10, 20, 30]
    # Pass a shallow copy so the function appends to a separate list.
    append_and_display(values.copy())
    print("Outside:", values)

    values = [10, 20, 30, 40]
    print("Sum:", calculate_sum(values))

    values = [1, 2, 3, 4, 5, 6]
    even_numbers = get_even(values)
    print(even_numbers)

    print(squares(5))

    numbers = [50, 10, 40, 20, 30]
    target = 20
    result = linear_search(numbers, target)
    if result == -1:
        print("Element not found")
    else:
        print("Element found at index:", result)

    numbers = [10, 20, 30, 40, 50, 60, 70]
    result = binary_search(numbers, 60)
    print("Index:", result)

    unsorted_numbers = [1, 4, 2, 3, 6, 5]
    sorted_numbers = sorted(unsorted_numbers)  # sorted() returns a sorted copy.
    print(sorted_numbers)

    names = ["David", "Al", "John", "Christopher"]
    names.sort(key=len)  # sort() changes the list using each item's length.
    print(names)

    students = [
        {"name": "Alex", "marks": 80},
        {"name": "John", "marks": 95},
        {"name": "David", "marks": 70}
    ]
    # The lambda function extracts marks to sort the records from highest to lowest.
    students.sort(key=lambda student: student["marks"], reverse=True)
    print(students)

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    # Traverse all columns in each row before advancing to the next row.
    for row in matrix:
        for value in row:
            print(value, end=" ")
        print()


if __name__ == "__main__":
    main()
