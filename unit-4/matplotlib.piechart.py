import matplotlib.pyplot as plt

languages = ['python', 'c','rust' , 'javascript','Go']
student=[100,200,300,40,80]

plt.pie(student, labels = languages,autopct='%1.5f%%',shadow=True, startangle=90,colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])
plt.title('Students using different programming languages')
plt.tight_layout()
plt.show()