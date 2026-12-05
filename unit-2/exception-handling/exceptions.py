"""Examples of catching, propagating, and explaining exceptions."""

try:
    number = int("hello")
except ValueError as e:
    print(f"ValueError occurred: {e}")

def function3():
    """Raise an exception by dividing by zero."""
    return 10 / 0

def function2():
    """Pass the exception from function3 to the caller."""
    return function3()

def function1():
    """Pass the exception from function2 to the caller."""
    return function2()

try:
    function1()
except ZeroDivisionError as e:
    print(f"ZeroDivisionError occurred: {e}")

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
    with open("student.txt", "r", encoding="utf-8") as file:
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
    db_connection = None
    if db_connection is None:
        raise ConnectionError("Failed to connect to the database")
    else:
        print("Database connection successful")
except ConnectionError as e:
    print(f"ConnectionError occurred: {e}")
