"""Read, clean, and summarize student records from a CSV file.

Definitions
    A CSV (comma-separated values) file stores rows as text. pandas reads
    those rows into a DataFrame, a labeled table. A filter keeps rows that
    match a condition. A group-by operation gathers rows with a shared value
    so each group can be summarized separately.

Use cases
    Import grade records, calculate totals, fill missing scores, or report
    average marks by department. Running the lesson writes output.csv beside
    the input file.
"""

from pathlib import Path

import pandas as pd

# Keep the CSV paths relative to this lesson, regardless of the working directory.
DATA_DIR = Path(__file__).resolve().parent
STUDENTS_FILE = DATA_DIR / "students.csv"


def main():
    """Show how to read, change, filter, and summarize tables with pandas."""
    # read_csv() loads a CSV file into a DataFrame (a table).
    students = pd.read_csv(STUDENTS_FILE)

    print(students)

    # to_csv() saves the table. index=False leaves out pandas' row labels.
    students.to_csv(DATA_DIR / "output.csv", index=False)

    # Read only the Name and Marks columns and stop after two data rows.
    students = pd.read_csv(STUDENTS_FILE, usecols=["Name", "Marks"], nrows=2)

    # pandas also reads tables from spreadsheets, JSON files, and databases.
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

    # Drop row label 0. The remaining row keeps its label, 1.
    students = students.drop(index=0)
    print(students)

    # This condition keeps only rows with marks greater than 80.
    print(students[students["Marks"] > 80])

    # .loc selects a cell by row label and column name.
    # Update row 1 because row 0 was removed above.
    students.loc[1, "Marks"] = 95

    # Map the old column name to the new one when renaming.
    students = students.rename(columns={"Marks": "Score"})
    print(students)

    # Apply each fill strategy to the same original column.
    scores_with_zero = students["Score"].fillna(0)

    # mean() calculates the average, ignoring missing values.
    scores_with_average = students["Score"].fillna(students["Score"].mean())
    print(scores_with_zero)
    print(scores_with_average)

    department_data = {
        "Department": ["CS", "IT", "CS", "IT"],
        "Marks": [80, 90, 70, 85],
    }

    # The dictionary keys become column names, and each list supplies column values.
    department_marks = pd.DataFrame(department_data)

    # For each department, select Marks and calculate that group's average.
    average_marks = department_marks.groupby("Department")["Marks"].mean()
    print(average_marks)


if __name__ == "__main__":
    main()
