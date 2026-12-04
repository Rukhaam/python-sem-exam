numbers=[10,20,30,40]
names=["John","Alice","Bob","Eve"]


print(numbers[0])  # Output: 10
print(names[1])    # Output: Alice 
print(numbers[-1]) # Output: 40
print(numbers[::2])
print(numbers[::-1])
numbers.append(50)
print(numbers)  # Output: [10, 20, 30, 40, 50]

numbers.extend([60,70])
print(numbers)

numbers.insert(1, 0)
print(numbers)  # Output: [10, 0, 20, 30, 40, 50, 60, 70]

numbers.remove(0)
print(numbers)

removed = numbers.pop()
print("Popped:", removed)
print("List:", numbers)

#refrence
a = [10, 20, 30]
b = a
b.append(40)
print(a)
print(b)

#Shallow Copy
a = [10, 20, 30]
b = a.copy()
c = a[:]
d = list(a)
b.append(40)
print(a)
print(b)
print(c)
print(d)

#Deep Copy
import copy
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0][0] = 100
print(a)
print(b)