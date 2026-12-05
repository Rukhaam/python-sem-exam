import pickle
from pathlib import Path

generated_dir = Path(__file__).resolve().parent / "files-generated"
generated_dir.mkdir(parents=True, exist_ok=True)
student_file = generated_dir / "students.pkl"
# student = {
#     "name": "Alex",
#     "age": 21,
#     "marks": [90, 85, 95]
# }



# with student_file.open("wb") as file:

#     pickle.dump(student, file)

# print("Object saved successfully")





students = [
    {"name": "Alex", "marks": 90},
    {"name": "John", "marks": 85},
    {"name": "David", "marks": 95}
]

# Store records
with open("students.pkl", "wb") as file:

    pickle.dump(students, file)

# Retrieve records
with open("students.pkl", "rb") as file:

    records = pickle.load(file)

for student in records:

    print(student["name"], student["marks"])