"""Examples of converting Python dictionaries to and from JSON text."""

import json


def main():
    """Run this lesson's examples when the file is executed directly."""
    student = {
        "name": "Alex",
        "marks": 95
    }

    # dumps() converts a Python object to JSON text; it does not write a file.
    json_text = json.dumps(student)
    print(json_text)

    # loads() converts JSON text back into a Python object, such as a dictionary.
    original_student = json.loads(json_text)
    print(original_student)


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
