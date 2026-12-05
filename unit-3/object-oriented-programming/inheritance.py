"""Reuse a parent's code with single and multiple inheritance."""


class Animal:
    """Store information that different animals can share."""

    def __init__(self, name, food):
        """Save the animal's name and food on the new object."""
        self.name = name
        self.food = food


class Dog(Animal):
    """Inherit the attributes of Animal and add a display method."""

    def __init__(self, name, food):
        """Let the parent initialize the attributes instead of repeating it."""
        # super() gives access to the next class in Python's method lookup order.
        super().__init__(name, food)

    def name_printer(self):
        """Display the attributes initialized by the parent."""
        print(self.name, self.food)


class A:
    """Provide the first parent's behavior."""

    def show_a(self):
        """Display a message supplied by class A."""
        print("Class A")


class B:
    """Provide the second parent's behavior."""

    def show_b(self):
        """Display a message supplied by class B."""
        print("Class B")


class C(A, B):
    """Inherit methods from both A and B (multiple inheritance)."""

    # pass leaves the class body empty; inherited methods are still available.
    pass


def main():
    """Run this lesson's examples when the file is executed directly."""
    dog = Dog("Xoro", "dog food")
    dog.name_printer()
    child = C()
    child.show_a()
    child.show_b()


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
