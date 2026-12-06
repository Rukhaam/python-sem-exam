"""Use conditions to choose which code runs.

Definitions
    A condition is an expression tested as true or false. An if/elif/else
    chain runs the first matching branch, or the else branch if nothing
    matches. A conditional expression uses a condition to choose a value.

Use cases
    Validate a score, assign a grade, or check whether a number is even.
"""


def main():
    """Practice decisions with comparisons and keyboard input."""
    first = 10
    second = 20
    maximum = first if first > second else second
    print("Maximum:", maximum)

    # input() reads text from the keyboard. int() converts it to a whole number.
    age = int(input("Enter your age: "))
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")

    value = int(input("Enter a number: "))
    # An even number has a remainder of zero when divided by two.
    if value % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

    a, b, c = 10, 50, 30
    largest = max(a, b, c)  # max() compares values and returns the largest.
    print("Largest:", largest)

    marks = int(input("Enter marks: "))
    # Reject out-of-range scores, then test the grade thresholds highest first.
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


# Python sets __name__ to "__main__" when this file is run directly.
if __name__ == "__main__":
    main()
