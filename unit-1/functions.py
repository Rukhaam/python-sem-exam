"""Examples of normal functions, recursion, and mutable argument behavior."""


def name_printer(name):
    """Print a greeting containing the supplied name."""
    print(f"Hello, {name}!")


def print_even_numbers(numbers):
    """Print every even number in the supplied list."""
    for number in numbers:
        if number % 2 == 0:
            print("The even number is:", number)


def addition_calculator(first, second):
    """Return the sum of two numbers."""
    return first + second


def change_number(number):
    """Reassign the local name; the caller still refers to the original integer."""
    number = number + 10
    print("Inside:", number)


def append_to_list(numbers):
    """Mutate a list that is passed to the function."""
    # append() changes the same list object that the caller supplied.
    numbers.append(40)


def replace_list(numbers):
    """Replace only the function's local list name, not the caller's list."""
    numbers = [100, 200]


def add_using_recursion(number):
    """Return the sum from number down to zero using recursion."""
    if number < 0:
        raise ValueError("number must be non-negative")
    # The base case stops recursion; each call otherwise moves closer to zero.
    if number == 0:
        return 0
    return number + add_using_recursion(number - 1)


def factorial(number):
    """Return number! using direct recursion."""
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


def tail_factorial(number, result=1):
    """Return number! while passing the running result as an argument."""
    # Python still uses a new stack frame for each tail-recursive call.
    if number < 0:
        raise ValueError("number must be non-negative")
    if number <= 1:
        return result
    return tail_factorial(number - 1, result * number)


def main():
    """Run this lesson's examples when the file is executed directly."""
    name_printer("Alice")

    print_even_numbers([10, 20, 11, 2, 3, 4, 5])

    print("The addition of two numbers is:", addition_calculator(10, 20))

    number = 5
    change_number(number)
    print("Outside:", number)

    values = [10, 20, 30]
    append_to_list(values)
    print(values)

    values = [10, 20, 30]
    replace_list(values)
    print(values)

    print("The addition of numbers from 1 to 5 is:", add_using_recursion(5))

    # input() reads text; int() converts it to a whole number.
    number = int(input("Enter a non-negative number: "))
    if number < 0:
        print("Invalid input")
    else:
        print("Factorial:", factorial(number))

    print("Tail-recursive factorial:", tail_factorial(5))


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
