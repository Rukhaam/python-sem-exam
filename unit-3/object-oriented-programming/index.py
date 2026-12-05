"""Create a student object and work with its attributes."""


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
    """Run this lesson's examples when the file is executed directly."""
    student = Student("RUKHAAM", 100)
    student.display()
    # getattr() reads an attribute using its name as text.
    print(getattr(student, "name"))
    # setattr() sets an attribute using its name as text.
    setattr(student, "marks", 100)
    # hasattr() checks whether an attribute exists and returns True or False.
    print(hasattr(student, "marks"))


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
