"""Convert a student dictionary to JSON text and back.

Definitions
    JSON is a text format for exchanging structured data. A JSON object
    holds named values and maps to a Python dictionary. Encoding creates JSON
    text from Python data. Decoding reads the text back into Python values.

Use cases
    Send records to a web API, exchange data between languages, or store
    configuration in a readable format.
"""

import json


def main():
    """Print the JSON string and the dictionary decoded from it."""
    student = {
        "name": "Alex",
        "marks": 95
    }

    # dumps() and loads() work with strings. dump() and load() work with files.
    json_text = json.dumps(student)
    print(json_text)

    # The JSON object becomes a Python dictionary with the original values.
    original_student = json.loads(json_text)
    print(original_student)


if __name__ == "__main__":
    main()
