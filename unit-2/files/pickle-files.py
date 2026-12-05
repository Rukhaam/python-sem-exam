import pickle
from pathlib import Path

"""Examples of serializing Python objects with pickle."""

generated_dir = Path(__file__).resolve().parent / "files-generated"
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
# pickle.load() restores the original Python object.
with student_file.open("rb") as file:
    records = pickle.load(file)

for student in records:
    print(student["name"], student["marks"])