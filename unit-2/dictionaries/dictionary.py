"""Examples of dictionary creation, lookup, updates, and nested values."""


def main():
    """Run this lesson's examples when the file is executed directly."""
    student = {
        "name": "Alex",
        "age": 21,
        "marks": 95
    }
    print(student["name"])  # Square brackets look up a value by key.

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
    print(squares)  # A dictionary comprehension creates key-value pairs.

    dictionary = {"name": "Rukhaam", "age": 21, "marks": 100}
    dictionary.update({"branch": "CSE"})  # update() adds or changes key-value pairs.
    print(dictionary)

    reference = dictionary.copy()  # copy() makes a separate shallow dictionary.
    reference.update({"age": 22})
    print(reference)
    print(dictionary)

    age = dictionary.get("age")  # get() returns the value, or None if the key does not exist.
    print(age)
    reference.clear()
    del reference

    topper = max(students, key=lambda roll: students[roll]["marks"])
    print("Topper:", topper)  # max() returns the key with the highest selected mark.
    print("Marks:", students[topper]["marks"])


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
