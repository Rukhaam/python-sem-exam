"""Compare class variables, instance variables, and three kinds of methods."""


class Student:
    """Show data shared by the class and data owned by each object."""

    college = "KU"  # Class variable: shared unless an object overrides it.

    def __init__(self, name):
        """Store a separate name for each new student."""
        self.name = name  # Instance variable: belongs to this object.


class Demo:
    """Show which value Python passes to each kind of method."""

    def instance_method(self):
        """Receive the current object automatically as self."""
        print("Instance method")

    # @classmethod makes Python pass the class instead of an object.
    @classmethod
    def class_method(cls):
        """Receive the class automatically as cls."""
        print("Class method:", cls.__name__)

    # @staticmethod needs neither an object (self) nor a class (cls).
    @staticmethod
    def static_method():
        """Run a helper operation kept inside the class."""
        print("Static method")


def main():
    """Run this lesson's examples when the file is executed directly."""
    first_student = Student("Alex")
    second_student = Student("John")
    print(first_student.name, first_student.college)
    print(second_student.name, second_student.college)
    demo = Demo()
    demo.instance_method()
    Demo.class_method()
    Demo.static_method()


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
