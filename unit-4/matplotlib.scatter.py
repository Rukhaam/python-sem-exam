"""Plot each language and its student count as a point.

Definitions
    A scatter plot draws one marker for each pair of x and y values.
    In this example x is a language category and y is its count.

Use cases
    Use points to compare counts at named positions. With two numeric axes,
    look for relationships such as study hours versus marks.
"""

import matplotlib.pyplot as plt

student=[100,200,300,40,80]
languages = ['python', 'c','rust' , 'javascript','Go']

# Pair each language with the count at the same list position.
plt.scatter(languages, student)
plt.xlabel('Languages')
plt.ylabel('Students')
plt.title('Scatter plot of students vs languages')
# Give the axis labels and title enough space inside the figure.
plt.tight_layout()
plt.show()

