try:
    number = int("hello")

except ValueError as e:
    print(f"ValueError occurred: {e}")



#exception propagation

def function3():
     return 10/0

def function2():
    return function3()
def function1():
    return function2()
try: 
    function1()

except ZeroDivisionError as e:
    print(f"ZeroDivisionError occurred: {e}")    



# exception handling with else and finally

number = 0
try:
    result = number / 2

except ZeroDivisionError as e:
    print(f"ZeroDivisionError occurred: {e}")

else:
    print(f"Result: {result}")

finally:
    print("This will always execute.")        

#exeptions with files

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

    #db connection

try:
    # Simulating a database connection
    db_connection = None  # Replace with actual database connection code

    if db_connection is None:
        raise ConnectionError("Failed to connect to the database")
    else:
        print("Database connection successful")

except ConnectionError as e:
    print(f"ConnectionError occurred: {e}")
