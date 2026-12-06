import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F"],
    "Marks": [40, 60, 70, 80, 90, 75],
    "Hours": [2, 3, 4, 6, 8, 5],
    "Gender": ["M", "F", "M", "F", "M", "F"]
})

#barplot
sns.set_palette("pastel")

sns.barplot(data=df, x="Name", y="Marks")
plt.show()


#histogram
sns.histplot(data=df, x="Marks", bins=5)
plt.show()

#PDF 
sns.kdeplot(data=df, x="Marks", fill=True,bw_adjust=0.5)
plt.show()

#countplot(no of observations in each category)
sns.countplot(data=df, x="Gender")
plt.show()

#box plot (qauntiles,outliners)
sns.boxplot(data=df, x="Gender", y="Marks")
plt.show()


#facet grid (multiple plots in one figure)
g = sns.FacetGrid(df, col="Gender")

g.map(sns.scatterplot, "Hours", "Marks")

plt.show()