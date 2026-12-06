"""Store and look up student data with dictionaries.

Definitions
    A dictionary maps unique keys to values. A key is the label used to
    look up a value. A nested dictionary stores another dictionary as a
    value. A dictionary comprehension builds pairs from an iterable.

Use cases
    Store records by roll number, look up a student's marks, or build a
    lookup table of numbers and their squares.
"""


def main():
    """Create, update, copy, and search student records."""
    student = {
        "name": "Alex",
        "age": 21,
        "marks": 95
    }
    print(student["name"])  # A missing key would raise KeyError.

    # dict() builds a dictionary from key-value pairs.
    student = dict([("name", "Alex"), ("age", 21), ("marks", 95)])
    print(student)

    removed = student.pop("age")  # pop() removes and returns a key's value.
    print("Removed:", removed)
    print(student)

    del student["marks"]  # del removes a key directly.
    print(student)
    student.clear()  # clear() removes every key and value.
    print(student)

    student = {"name": "Alex", "age": 21, "marks": 95}
    for key in student:
        print(key)  # Iterating a dictionary visits its keys.
    for value in student.values():
        print(value)  # values() visits every stored value.

    # The outer keys are roll numbers. Each value is a student record.
    students = {
        101: {"name": "Alex", "marks": 90},
        102: {"name": "John", "marks": 85}
    }
    print(students[101]["name"])
    print(students[102]["marks"])
    for roll, details in students.items():
        print(roll, details["name"], details["marks"])  # items() returns key-value pairs.

    print("name" in student)  # in checks dictionary keys.
    print("marks" in student)
    print("Alex" in student.values())  # values() can be searched for a value.

    squares = {number: number ** 2 for number in range(1, 6)}
    print(squares)

    dictionary = {"name": "Rukhaam", "age": 21, "marks": 100}
    dictionary.update({"branch": "CSE"})  # update() adds or changes key-value pairs.
    print(dictionary)

    # A shallow copy is a new dictionary whose values initially refer to the same objects.
    reference = dictionary.copy()
    reference.update({"age": 22})
    print(reference)
    print(dictionary)

    age = dictionary.get("age")  # get() returns the value, or None if the key does not exist.
    print(age)
    reference.clear()
    del reference

    # Compare roll numbers by their associated marks to find the highest-scoring student.
    topper = max(students, key=lambda roll: students[roll]["marks"])
    print("Topper:", topper)
    print("Marks:", students[topper]["marks"])


if __name__ == "__main__":
    main()
