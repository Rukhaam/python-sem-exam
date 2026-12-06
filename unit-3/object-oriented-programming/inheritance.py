"""Reuse attributes and methods with single and multiple inheritance.

Definitions
    A base class provides behavior that a subclass can inherit. Single
    inheritance uses one base class. Multiple inheritance uses two or more.
    The method resolution order (MRO) determines where Python looks for
    attributes and methods. super() delegates to the next class in that order.

Use cases
    Give different animal types shared attributes, or combine behaviors from
    several classes in a single object.
"""


class Animal:
    """Store information that different animals can share."""

    def __init__(self, name, food):
        """Save the animal's name and food on the new object."""
        self.name = name
        self.food = food


class Dog(Animal):
    """Inherit the attributes of Animal and add a display method."""

    def __init__(self, name, food):
        """Delegate initialization of the shared attributes to Animal."""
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

    # Inheritance supplies both methods, so C needs no method definitions here.
    pass


def main():
    """Call methods on objects that inherit from one or two base classes."""
    dog = Dog("Xoro", "dog food")
    dog.name_printer()
    child = C()
    child.show_a()
    child.show_b()


if __name__ == "__main__":
    main()
