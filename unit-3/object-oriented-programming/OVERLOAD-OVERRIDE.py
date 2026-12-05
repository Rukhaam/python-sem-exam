"""Compare flexible arguments (overloading-like behavior) with overriding."""

# METHOD OVERLOADING (using variable arguments)
# Overloading lets the same method work with different numbers of arguments.
# Python does not support separate same-name method definitions like Java.
# We can achieve similar behavior with *args.


class Calculator:
    """Use one flexible method instead of several same-name definitions."""

    def add(self, *numbers):
        """Return the total of any number of numeric arguments (zero if empty)."""
        # self refers to the object calling this method.
        # *numbers collects all supplied numbers into a tuple.
        # sum() adds the values and returns their total.
        return sum(numbers)

# METHOD OVERRIDING
# A child class provides its own version of a parent class method.


class Animal:
    """Define a default sound that child classes may replace."""

    def sound(self):
        """Display the default animal sound."""
        print("Animal sound")


class Dog(Animal):
    """Inherit from Animal and provide a dog-specific sound."""
    # Overrides sound() inherited from Animal.
    def sound(self):
        """Replace the inherited sound with Bark."""
        print("Bark")


class Cat(Animal):
    """Inherit from Animal and provide a cat-specific sound."""
    # Overrides sound() inherited from Animal.
    def sound(self):
        """Replace the inherited sound with Meow."""
        print("Meow")


def main():
    """Run this lesson's examples when the file is executed directly."""
    calculator = Calculator()

    # The same add() method accepts two, three, or four numbers.
    # print() displays the returned answer in the terminal.
    print("Adding two numbers:", calculator.add(10, 20))          # 30
    print("Adding three numbers:", calculator.add(10, 20, 30))    # 60
    print("Adding four numbers:", calculator.add(10, 20, 30, 40))  # 100

    cat = Cat()
    cat.sound()  # Calls Cat.sound() and displays Meow.

    dog = Dog()
    dog.sound()  # Calls Dog.sound() and displays Bark.


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
