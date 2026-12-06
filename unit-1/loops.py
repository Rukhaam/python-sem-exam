"""Repeat work with for loops, while loops, and nested loops.

Definitions
    An iterable supplies items one at a time. A for loop visits those items.
    A while loop repeats as long as its condition is true. A nested loop
    runs inside another loop.

Use cases
    Process a list, count repeated steps, reverse digits, or print a pattern
    one row at a time.
"""


def main():
    """Compare loops over ranges, list items, digits, and rows."""
    # range(1, 10) supplies the integers 1 through 9.
    for number in range(1, 10):
        print(number)

    values = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for number in values:
        print(number)  # This loop visits every item in the list.

    counter = 1
    while counter <= 5:
        print(counter)
        counter += 1  # Move toward the loop's stopping condition.

    number = int(input("Enter a positive number: "))
    reverse = 0
    while number > 0:
        digit = number % 10  # % returns the final digit.
        reverse = reverse * 10 + digit  # Shift the result left and append the digit.
        number //= 10  # // removes the final digit.
    print("Reverse:", reverse)

    # The outer loop chooses the row. The inner loop prints that row's stars.
    height = 5
    for row in range(1, height + 1):
        for _ in range(row):
            print("*", end=" ")  # end changes the string printed after each star.
        print()  # print() moves to the next line.


if __name__ == "__main__":
    main()
