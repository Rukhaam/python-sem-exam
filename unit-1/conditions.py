"""Examples of if, elif, else, and nested conditions."""


def main():
    """Run this lesson's examples when the file is executed directly."""
    first = 10
    second = 20
    maximum = first if first > second else second  # Ternary form chooses one of two values.
    print("Maximum:", maximum)

    # input() reads text from the keyboard; int() converts it to a whole number.
    age = int(input("Enter your age: "))
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")

    value = int(input("Enter a number: "))
    if value % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

    a, b, c = 10, 50, 30
    largest = max(a, b, c)  # max() compares values and returns the largest.
    print("Largest:", largest)

    marks = int(input("Enter marks: "))
    if marks < 0 or marks > 100:
        print("Invalid marks")
    elif marks >= 90:
        print("Grade A+")
    elif marks >= 80:
        print("Grade A")
    elif marks >= 70:
        print("Grade B")
    elif marks >= 60:
        print("Grade C")
    elif marks >= 40:
        print("Grade D")
    else:
        print("Fail")


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
