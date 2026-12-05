"""Examples of for loops, while loops, and nested loops."""


def main():
    """Run this lesson's examples when the file is executed directly."""
    for number in range(1, 10):
        print(number)  # range() supplies each number, and stop 10 is excluded.

    values = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for number in values:
        print(number)  # This loop visits every item in the list.

    counter = 1
    while counter <= 5:
        print(counter)  # while repeats until the condition becomes false.
        counter += 1  # Incrementing avoids an infinite loop.

    number = int(input("Enter a positive number: "))  # input() reads text; int() converts it.
    reverse = 0
    while number > 0:
        digit = number % 10  # % returns the final digit.
        reverse = reverse * 10 + digit
        number //= 10  # // removes the final digit.
    print("Reverse:", reverse)

    height = 5
    for row in range(1, height + 1):
        for _ in range(row):
            print("*", end=" ")  # end changes the string printed after each star.
        print()  # print() moves to the next line.


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
