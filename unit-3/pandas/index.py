"""Work with pandas Series and DataFrames.

Definitions
    A Series is a one-dimensional set of values with labels. A DataFrame
    is a table with row and column labels. An index holds the row labels.
    loc selects by label, and iloc selects by zero-based position.

Use cases
    Store student records, retrieve a score by label, summarize marks, or
    sort records by age and score.
"""

import pandas as pd


def main():
    """Build labeled data, inspect a table, select cells, and summarize and sort marks."""
    series = pd.Series([10, 20, 30])  # The default labels are 0, 1, and 2.
    print(series)
    print(type(series))

    # A custom index gives meaningful labels to Series values.
    series = pd.Series([90, 80, 70], index=["Math", "Python", "OS"])
    print(series["Python"])

    # A dictionary creates Series labels from dictionary keys.
    series = pd.Series({"Math": 90, "Python": 80})
    print(series)

    data = {
        "Name": ["Ali", "John", "Sam", "David"],
        "Marks": [80, 90, 70, 85],
        "Age": [20, 21, 20, 22]
    }
    dataframe = pd.DataFrame(data)  # DataFrame creates a table from column data.
    print(dataframe)
    print(dataframe["Name"])  # Square brackets select a column.

    print(dataframe.shape)  # shape returns row and column counts.
    print(dataframe.columns)  # columns lists column names.
    print(dataframe.index)  # index lists row labels.
    print(dataframe.size)  # size counts all table values.
    dataframe.info()  # Prints column types and non-missing counts.
    print(dataframe.describe())  # describe() summarizes numeric columns.

    # Both select the same cell here because the default row labels match positions.
    print(dataframe.loc[1, "Name"])
    print(dataframe.iloc[1, 0])

    print(dataframe["Marks"].mean())  # mean() calculates the average.
    print(dataframe["Marks"].max())  # max() finds the largest value.
    print(dataframe["Marks"].min())  # min() finds the smallest value.
    print(dataframe["Marks"].median())  # median() finds the middle value.

    print(dataframe.sort_values(by="Marks"))  # Ascending is the default order.
    print(dataframe.sort_values(by="Marks", ascending=False))
    # Sort age from low to high, then marks from high to low within the same age.
    print(dataframe.sort_values(by=["Age", "Marks"], ascending=[True, False]))


if __name__ == "__main__":
    main()
