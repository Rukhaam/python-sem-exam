"""Examples of normal functions, recursion, and mutable argument behavior."""


def name_printer(name):
    """Print a greeting containing the supplied name."""
    print(f"Hello, {name}!")


name_printer("Alice")


def print_even_numbers(numbers):
    """Print every even number in the supplied list."""
    for number in numbers:
        if number % 2 == 0:
            print("The even number is:", number)


print_even_numbers([10, 20, 11, 2, 3, 4, 5])


def addition_calculator(first, second):
    """Return the sum of two numbers."""
    return first + second


print("The addition of two numbers is:", addition_calculator(10, 20))


def change_number(number):
    """Change a local copy of an immutable integer."""
    number = number + 10
    print("Inside:", number)


number = 5
change_number(number)
print("Outside:", number)


def append_to_list(numbers):
    """Mutate a list that is passed to the function."""
    numbers.append(40)


values = [10, 20, 30]
append_to_list(values)
print(values)


def replace_list(numbers):
    """Replace only the function's local list name, not the caller's list."""
    numbers = [100, 200]


values = [10, 20, 30]
replace_list(values)
print(values)


def add_using_recursion(number):
    """Return the sum from number down to zero using recursion."""
    if number == 0:
        return 0
    return number + add_using_recursion(number - 1)


print("The addition of numbers from 1 to 5 is:", add_using_recursion(5))


def factorial(number):
    """Return number! using direct recursion."""
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


n = int(input("Enter a non-negative number: "))
if n < 0:
    print("Invalid input")
else:
    print("Factorial:", factorial(n))


def tail_factorial(number, result=1):
    """Return number! while passing the running result as an argument."""
    if number <= 1:
        return result
    return tail_factorial(number - 1, result * number)


print("Tail-recursive factorial:", tail_factorial(5))