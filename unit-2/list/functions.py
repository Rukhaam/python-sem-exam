"""Examples of list argument behavior, searching, sorting, and matrices."""


def modify_in_place(numbers):
    """Change values inside the supplied list directly."""
    # append() adds one item to the end of the existing list.
    numbers.append(40)
    numbers[0] = 100


def append_and_display(numbers):
    """Add a value inside the function to show copy behavior."""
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
    """Find target by checking each item from left to right."""
    # enumerate() gives each item together with its zero-based position.
    for index, number in enumerate(numbers):
        if number == target:
            return index
    return -1  # A negative result means the target was not found.


def binary_search(numbers, target):
    """Return the target index, or -1; numbers must be sorted ascending."""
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
    """Run this lesson's examples when the file is executed directly."""
    values = [10, 20, 30]
    modify_in_place(values)
    print(values)

    values = [10, 20, 30]
    # copy() creates a separate outer list, so the original is unchanged.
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
    students.sort(key=lambda student: student["marks"], reverse=True)  # lambda creates a short key function.
    print(students)

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    for row in matrix:
        for value in row:
            print(value, end=" ")
        print()


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
