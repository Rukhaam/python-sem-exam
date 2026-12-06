"""Explore student marks and study hours with Seaborn's statistical plots.

Definitions
    A bar plot estimates a numeric value per category, and a count plot
    counts rows per category. A histogram counts values in numeric bins.
    Kernel density estimation (KDE) draws a smooth estimate of a distribution.
    A box plot summarizes a distribution with quartiles and flags potential
    outliers. A FacetGrid creates one panel for each group.

Use cases
    Compare marks across groups, inspect the spread of scores, or explore
    how study hours relate to marks in separate panels.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F"],
    "Marks": [40, 60, 70, 80, 90, 75],
    "Hours": [2, 3, 4, 6, 8, 5],
    "Gender": ["M", "F", "M", "F", "M", "F"]
})

# Use a shared palette for the examples.
sns.set_palette("pastel")

# barplot() uses the mean by default. Each name here has one mark.
sns.barplot(data=df, x="Name", y="Marks")
plt.show()


# Group marks using five intervals and count the observations in each.
sns.histplot(data=df, x="Marks", bins=5)
plt.show()

# Fill the estimated density. A smaller bw_adjust makes the curve less smooth.
sns.kdeplot(data=df, x="Marks", fill=True,bw_adjust=0.5)
plt.show()

# Count student rows in each gender category.
sns.countplot(data=df, x="Gender")
plt.show()

# The box spans the middle half of the scores, with a line at the median.
sns.boxplot(data=df, x="Gender", y="Marks")
plt.show()


# Draw the same scatter plot in one panel per gender category.
g = sns.FacetGrid(df, col="Gender")

# map() supplies the Hours and Marks columns from each panel's group.
g.map(sns.scatterplot, "Hours", "Marks")

plt.show()
