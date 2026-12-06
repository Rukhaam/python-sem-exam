"""Compare a flexible method call with subclass method overriding.

Definitions
    Method overloading gives the same method name several signatures. In a
    Python class, a later definition with the same name replaces the earlier
    one. One method can instead use *args to collect extra positional arguments
    in a tuple. Overriding is when a subclass defines its own inherited method.

Use cases
    Accept varying numbers of values in a calculator or give each animal
    type its own sound behind a shared method name.
"""


class Calculator:
    """Add any number of values through one method."""

    def add(self, *numbers):
        """Return the total of any number of numeric arguments (zero if empty)."""
        # *numbers collects the supplied positional arguments for sum().
        return sum(numbers)


class Animal:
    """Define a default sound that child classes may replace."""

    def sound(self):
        """Display the default animal sound."""
        print("Animal sound")


class Dog(Animal):
    """Inherit from Animal and provide a dog-specific sound."""

    def sound(self):
        """Print the dog-specific sound."""
        print("Bark")


class Cat(Animal):
    """Inherit from Animal and provide a cat-specific sound."""

    def sound(self):
        """Print the cat-specific sound."""
        print("Meow")


def main():
    """Call add() with different argument counts and use the overridden methods."""
    calculator = Calculator()

    # All three calls use the same method with a different number of arguments.
    print("Adding two numbers:", calculator.add(10, 20))          # 30
    print("Adding three numbers:", calculator.add(10, 20, 30))    # 60
    print("Adding four numbers:", calculator.add(10, 20, 30, 40))  # 100

    # The type of the object determines which sound() implementation runs.
    cat = Cat()
    cat.sound()  # Calls Cat.sound() and displays Meow.

    dog = Dog()
    dog.sound()  # Calls Dog.sound() and displays Bark.


if __name__ == "__main__":
    main()
