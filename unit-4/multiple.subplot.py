"""Place a line plot, bar chart, scatter plot, and histogram in one figure.

Definitions
    A figure is the full canvas. A subplot is one plotting area within the
    figure. pyplot.subplot(rows, columns, position) selects an area using
    one-based positions across each row, starting at the top left.

Use cases
    Compare chart types side by side or show several views of the same
    dataset in a report.
"""

import matplotlib.pyplot as plt


x = [1,2,3,4]
y = [10,20,30,40]

# The first two plots occupy the top row of the 2-by-2 grid.
plt.subplot(2,2,1)
plt.plot(x,y)

plt.subplot(2,2,2)
plt.bar(x,y)

# The bottom row contains the scatter plot and the distribution of y.
plt.subplot(2,2,3)
plt.scatter(x,y)

plt.subplot(2,2,4)
plt.hist(y)


# Adjust spacing between the plotting areas before showing the figure.
plt.tight_layout()
plt.show()


# subplots() can create the figure and axes together. The axes use zero-based indexing.
# fig, ax = plt.subplots(1, 2)
# ax[0].plot(x, y)
# ax[1].bar(x, y)
