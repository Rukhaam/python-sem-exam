"""Examples of catching, propagating, and explaining exceptions."""

from pathlib import Path


def function3():
    """Raise an exception by dividing by zero."""
    return 10 / 0


def function2():
    """Pass the exception from function3 to the caller."""
    return function3()


def function1():
    """Pass the exception from function2 to the caller."""
    return function2()


def main():
    """Run this lesson's examples when the file is executed directly."""
    # try runs code that may fail; except handles the named error.
    try:
        number = int("hello")
    except ValueError as e:
        print(f"ValueError occurred: {e}")

    try:
        function1()
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError occurred: {e}")

    # else runs if try succeeds; finally runs whether or not an error occurs.
    number = 0
    try:
        result = number / 2
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError occurred: {e}")
    else:
        print(f"Result: {result}")
    finally:
        print("This will always execute.")

    try:
        # Use a path next to this script so the working folder does not matter.
        with (Path(__file__).resolve().parent / "student.txt").open("r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print("File does not exist")
    except PermissionError:
        print("Permission denied")
    except OSError as error:
        print("File error:", error)
    finally:
        print("File operation completed")

    try:
        # This simulates a failed connection; no real database is contacted.
        db_connection = None
        if db_connection is None:
            raise ConnectionError("Failed to connect to the database")
        else:
            print("Database connection successful")
    except ConnectionError as e:
        print(f"ConnectionError occurred: {e}")


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
