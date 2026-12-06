"""Define reusable functions and see how they handle inputs and results.

Definitions
    A function is a named block of code that runs when called. A parameter
    is a name in its definition, and an argument is a value supplied in a
    call. A return statement sends a result back to the caller. Mutation
    changes an existing object. Recursion is when a function calls itself,
    and a base case is the condition that ends those calls.

Use cases
    Reuse a calculation, change a shared list, or break a problem such as
    factorial into smaller versions of itself.
"""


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
    """Print a larger number after binding the local name to a new integer."""
    number = number + 10
    print("Inside:", number)


def append_to_list(numbers):
    """Mutate a list that is passed to the function."""
    # append() changes the same list object that the caller supplied.
    numbers.append(40)


def replace_list(numbers):
    """Bind the local parameter to a new list, leaving the supplied list intact."""
    numbers = [100, 200]


def add_using_recursion(number):
    """Return the sum from number down to zero using recursion."""
    if number < 0:
        raise ValueError("number must be non-negative")
    # Zero ends the recursion. Subtracting one brings each call closer to it.
    if number == 0:
        return 0
    return number + add_using_recursion(number - 1)


def factorial(number):
    """Return the product of the integers from 1 through number, with 0! = 1."""
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


def tail_factorial(number, result=1):
    """Compute factorial with an accumulator that stores the running product."""
    # Python still uses a new stack frame for each tail-recursive call.
    if number < 0:
        raise ValueError("number must be non-negative")
    if number <= 1:
        return result
    return tail_factorial(number - 1, result * number)


def main():
    """Call functions that print, return values, mutate lists, and recurse."""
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

    # Factorial in this lesson expects a non-negative integer.
    number = int(input("Enter a non-negative number: "))
    if number < 0:
        print("Invalid input")
    else:
        print("Factorial:", factorial(number))

    print("Tail-recursive factorial:", tail_factorial(5))


if __name__ == "__main__":
    main()
