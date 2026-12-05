import json

"""Examples of converting Python dictionaries to and from JSON text."""

student = {
    "name": "Alex",
    "marks": 95
}

# dumps() serializes a Python object into a JSON-formatted string.
json_text = json.dumps(student)
print(json_text)

# loads() deserializes JSON text back into a Python object.
original_student = json.loads(json_text)
print(original_student)