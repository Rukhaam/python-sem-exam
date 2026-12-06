"""Handle errors and trace how exceptions travel between functions.

Definitions
    An exception describes a problem or other unusual event during execution.
    A try block contains code that may raise one. An except block handles
    matching exceptions. Propagation passes an exception up through callers
    until a matching handler is found. The raise statement triggers an exception.

Use cases
    Handle invalid input, explain a failed file read, or clean up after an
    operation whether it succeeds or fails.
"""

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
    """Demonstrate conversion, arithmetic, file access, and a simulated connection error."""
    # int() raises ValueError when the text is invalid for an integer.
    try:
        number = int("hello")
    except ValueError as e:
        print(f"ValueError occurred: {e}")

    # The error from function3() reaches the handler through function2() and function1().
    try:
        function1()
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError occurred: {e}")

    # else runs if try succeeds. finally runs whether the division succeeds or fails.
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
    # Handle the more general file error after the specific file errors.
    except OSError as error:
        print("File error:", error)
    finally:
        print("File operation completed")

    try:
        # None stands in for an unavailable database connection.
        db_connection = None
        if db_connection is None:
            raise ConnectionError("Failed to connect to the database")
        else:
            print("Database connection successful")
    except ConnectionError as e:
        print(f"ConnectionError occurred: {e}")


if __name__ == "__main__":
    main()
