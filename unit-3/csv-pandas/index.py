"""Read student CSV data, edit columns and rows, and summarize marks."""

from pathlib import Path

import pandas as pd

# Path() represents a file path. resolve() gets its full path.
# .parent gives the folder containing this Python file.
DATA_DIR = Path(__file__).resolve().parent
STUDENTS_FILE = DATA_DIR / "students.csv"


def main():
    """Show how to read, change, filter, and summarize tables with pandas."""
    # read_csv() loads a CSV file into a DataFrame (a table).
    students = pd.read_csv(STUDENTS_FILE)

    # print() displays a value in the terminal.
    print(students)

    # to_csv() saves the table. index=False leaves out pandas' row labels.
    students.to_csv(DATA_DIR / "output.csv", index=False)

    # usecols selects columns; nrows limits how many rows are read.
    students = pd.read_csv(STUDENTS_FILE, usecols=["Name", "Marks"], nrows=2)

    # Other ways to load tables (examples only):
    # pd.read_excel("data.xlsx") reads an Excel file.
    # pd.read_json("data.json") reads a JSON file.
    # pd.read_sql(query, connection) reads the result of a database query.

    # Assigning to a new column creates it for every row.
    students["Bonus"] = 5
    students["Total"] = students["Marks"] + students["Bonus"]
    print(students)

    # drop(columns=...) returns a table without the named columns.
    students = students.drop(columns=["Total"])
    print(students)

    # drop(index=...) removes a row by label. Other labels stay the same.
    students = students.drop(index=0)
    print(students)

    # This condition keeps only rows with marks greater than 80.
    print(students[students["Marks"] > 80])

    # .loc selects a cell by row label and column name.
    # Update row 1 because row 0 was removed above.
    students.loc[1, "Marks"] = 95

    # rename() changes column names using an old-name: new-name mapping.
    students = students.rename(columns={"Marks": "Score"})
    print(students)

    # fillna() replaces missing values. Show two independent options so
    # filling with zero does not hide the example of filling with the average.
    scores_with_zero = students["Score"].fillna(0)

    # mean() calculates the average, ignoring missing values.
    scores_with_average = students["Score"].fillna(students["Score"].mean())
    print(scores_with_zero)
    print(scores_with_average)

    department_data = {
        "Department": ["CS", "IT", "CS", "IT"],
        "Marks": [80, 90, 70, 85],
    }

    # DataFrame() creates a table from a dictionary; keys become column names.
    department_marks = pd.DataFrame(department_data)

    # groupby() puts rows with the same department together.
    # ["Marks"] selects their marks; mean() finds each department's average.
    average_marks = department_marks.groupby("Department")["Marks"].mean()
    print(average_marks)


# Call main() only when running this file directly, not when importing it.


if __name__ == "__main__":
    main()
