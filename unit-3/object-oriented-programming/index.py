"""Create a Student object and access its attributes.

Definitions
    A class defines the structure and behavior of its objects. An instance is
    one object created from a class. An attribute is a named value on an
    object or class. A method is a function defined on a class, and self
    refers to the instance calling an instance method.

Use cases
    Keep a student's name and marks together and display them through a
    method. Use an attribute name supplied as text when it is chosen at runtime.
"""


class Student:
    """Keep a student's name and marks together in one object."""

    def __init__(self, name, marks):
        """Set the starting values when Student(...) creates an object."""
        # self refers to this particular student, so each object has its own data.
        self.name = name
        self.marks = marks

    def display(self):
        """Display this student's name and marks."""
        print(self.name, self.marks)


def main():
    """Create a student and demonstrate attribute access by name."""
    student = Student("RUKHAAM", 100)
    student.display()
    # getattr() reads an attribute using its name as text.
    print(getattr(student, "name"))
    # setattr() can assign an attribute whose name is a string.
    setattr(student, "marks", 100)
    # hasattr() tests whether this attribute can be accessed.
    print(hasattr(student, "marks"))


if __name__ == "__main__":
    main()
