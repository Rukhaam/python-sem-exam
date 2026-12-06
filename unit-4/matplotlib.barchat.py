import matplotlib.pyplot as plt


languages = ['python', 'c','rust' , 'javascript','Go']
student=[100,200,300,40,80]

plt.bar(languages,student)
plt.xlabel('languages')
plt.ylabel('students')
plt.tight_layout()
plt.show()