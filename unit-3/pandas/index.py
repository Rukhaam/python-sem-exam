"""Examples of Pandas Series, DataFrames, indexing, summaries, and sorting."""

import pandas as pd


def main():
    """Run this lesson's examples when the file is executed directly."""
    series = pd.Series([10, 20, 30])  # Series() creates a single column of values with row labels.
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
    dataframe.info()  # info() summarizes types and missing values.
    print(dataframe.describe())  # describe() summarizes numeric columns.

    print(dataframe.loc[1, "Name"])  # loc[] selects using labels.
    print(dataframe.iloc[1, 0])  # iloc[] selects using integer positions.

    print(dataframe["Marks"].mean())  # mean() calculates the average.
    print(dataframe["Marks"].max())  # max() finds the largest value.
    print(dataframe["Marks"].min())  # min() finds the smallest value.
    print(dataframe["Marks"].median())  # median() finds the middle value.

    print(dataframe.sort_values(by="Marks"))  # sort_values() sorts rows.
    print(dataframe.sort_values(by="Marks", ascending=False))
    # Sort age from low to high, then marks from high to low within the same age.
    print(dataframe.sort_values(by=["Age", "Marks"], ascending=[True, False]))


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
