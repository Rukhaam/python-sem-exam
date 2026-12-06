"""Compare student counts across programming languages with a bar chart.

Definitions
    A bar chart shows a separate bar for each category. The height of each
    bar represents its numeric value, here a count of students.

Use cases
    Compare counts across languages, products, or survey responses.
"""

import matplotlib.pyplot as plt


# The language and count at the same list position form one bar.
languages = ['python', 'c','rust' , 'javascript','Go']
student=[100,200,300,40,80]

plt.bar(languages,student)
plt.xlabel('languages')
plt.ylabel('students')
# Adjust spacing so the labels fit inside the figure.
plt.tight_layout()
plt.show()
