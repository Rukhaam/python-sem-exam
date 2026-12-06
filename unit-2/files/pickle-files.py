"""Save and restore Python objects with pickle.

Definitions
    Serialization converts an object into a form that can be saved.
    Deserialization reconstructs the object. pickle.dump() writes an object
    to a binary file, and pickle.load() reads it back.

Use cases
    Save Python-specific data between runs, such as a list of student records.
    This lesson writes and reads files-generated/students.pkl.
"""

import pickle

from pathlib import Path


def main():
    """Round-trip student records through a binary pickle file."""
    generated_dir = Path(__file__).resolve().parent / "files-generated"
    # Allow the output directory to exist already so the lesson can run again.
    generated_dir.mkdir(parents=True, exist_ok=True)
    student_file = generated_dir / "students.pkl"

    students = [
        {"name": "Alex", "marks": 90},
        {"name": "John", "marks": 85},
        {"name": "David", "marks": 95}
    ]

    # "wb" writes bytes and replaces the file when it already exists.
    with student_file.open("wb") as file:
        pickle.dump(students, file)

    # "rb" reads bytes. Only unpickle trusted data because pickle.load() can
    # execute code. The file here is the one just written above.
    with student_file.open("rb") as file:
        records = pickle.load(file)

    for student in records:
        print(student["name"], student["marks"])


if __name__ == "__main__":
    main()
