import json

student = {
    "name": "Alex",
    "marks": 95
}

# Serialization
data = json.dumps(student)

print(data)

# Deserialization
original = json.loads(data)

print(original)