"""Examples of serializing Python objects with pickle."""

import pickle

from pathlib import Path


def main():
    """Run this lesson's examples when the file is executed directly."""
    generated_dir = Path(__file__).resolve().parent / "files-generated"
    # mkdir() creates missing folders; exist_ok=True allows an existing folder.
    generated_dir.mkdir(parents=True, exist_ok=True)
    student_file = generated_dir / "students.pkl"

    students = [
        {"name": "Alex", "marks": 90},
        {"name": "John", "marks": 85},
        {"name": "David", "marks": 95}
    ]

    # open() in "wb" mode creates a binary file for writing.
    # pickle.dump() serializes and writes the list to the file.
    with student_file.open("wb") as file:
        pickle.dump(students, file)

    # open() in "rb" mode opens a binary file for reading.
    # pickle.load() restores the Python object. Only load trusted pickle files:
    # loading a pickle can execute code. This example reads the file it just wrote.
    with student_file.open("rb") as file:
        records = pickle.load(file)

    for student in records:
        print(student["name"], student["marks"])


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
