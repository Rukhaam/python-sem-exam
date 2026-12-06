import matplotlib.pyplot as plt

student=[100,200,300,40,80]
languages = ['python', 'c','rust' , 'javascript','Go']

plt.scatter(languages, student)
plt.xlabel('Languages')
plt.ylabel('Students')
plt.title('Scatter plot of students vs languages')
plt.tight_layout()
plt.show()

