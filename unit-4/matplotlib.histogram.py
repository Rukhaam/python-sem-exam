"""Show how student marks are distributed with a histogram.

Definitions
    A histogram groups numeric values into intervals called bins. Frequency
    counts how many values fall in each bin. The bin edges set the start and
    end of each interval.

Use cases
    See where most marks fall, how spread out they are, or whether gaps
    appear in the score ranges.
"""

import matplotlib.pyplot as plt

marks = [20,30,40,33,21,26,27,11,0,45,80,21,33,44,33,2,1,100,90,87,65]

# Each bin includes its lower edge. The final bin also includes 100.
plt.hist(marks, bins=[0,10,20,30,40,50,60,70,80,90,100],edgecolor='black')
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.show()
