import matplotlib.pyplot as plt


x = [1,2,3,4]
y = [10,20,30,40]

plt.subplot(2,2,1)
plt.plot(x,y)

plt.subplot(2,2,2)
plt.bar(x,y)

plt.subplot(2,2,3)
plt.scatter(x,y)

plt.subplot(2,2,4)
plt.hist(y)


plt.tight_layout()
plt.show()


#fig, ax = plt.subplots(1, 2)

 #ax[0].plot(x, y)
# ax[1].bar(x, y)