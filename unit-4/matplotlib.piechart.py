"""Show each programming language's share of the total student count.

Definitions
    A pie chart divides a circle into slices. Each slice represents its
    category's value divided by the sum of all values. Matplotlib's autopct
    option formats the percentage written inside a slice.

Use cases
    Show the makeup of a whole, such as the share of responses in each of
    a few mutually exclusive survey categories.
"""

import matplotlib.pyplot as plt

languages = ['python', 'c','rust' , 'javascript','Go']
student=[100,200,300,40,80]

# Format each share to five decimal places. %% displays a percent sign.
plt.pie(student, labels = languages,autopct='%1.5f%%',shadow=True, startangle=90,colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])
plt.title('Students using different programming languages')
# Adjust spacing to fit the title and slice labels.
plt.tight_layout()
plt.show()
