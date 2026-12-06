"""Compare shared class data, per-instance data, and three method types.

Definitions
    A class variable is defined on the class. An instance variable belongs
    to one object. An instance method receives self, a class method receives
    cls, and a static method receives only the arguments passed by the caller.

Use cases
    Use a class variable for a college shared by students, an instance
    variable for each name, a class method for actions on the class, and a
    static method for a helper that belongs with the class.
"""


class Student:
    """Show data shared by the class and data owned by each object."""

    college = "KU"  # Students can look up this shared value through the class.

    def __init__(self, name):
        """Store a separate name for each new student."""
        self.name = name  # Each instance stores its own name.


class Demo:
    """Show which value Python passes to each kind of method."""

    def instance_method(self):
        """Receive the current object automatically as self."""
        print("Instance method")

    # @classmethod binds this method to the class and supplies cls.
    @classmethod
    def class_method(cls):
        """Receive the class automatically as cls."""
        print("Class method:", cls.__name__)

    # @staticmethod leaves the parameter list exactly as defined.
    @staticmethod
    def static_method():
        """Run a helper operation kept inside the class."""
        print("Static method")


def main():
    """Compare two student instances and call all three kinds of method."""
    first_student = Student("Alex")
    second_student = Student("John")
    print(first_student.name, first_student.college)
    print(second_student.name, second_student.college)
    demo = Demo()
    demo.instance_method()
    Demo.class_method()
    Demo.static_method()


if __name__ == "__main__":
    main()
