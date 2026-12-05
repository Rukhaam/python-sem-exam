numbers = (10, 20, 30)
mixed = (10, "Python", True)
empty = ()

print(numbers)
print(mixed)
print(empty)

a = (10)
b = (10,)

print(type(a))
print(type(b))


numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[-1])
print(numbers[1:4])


a = (1, 2, 3)
b = (4, 5)

print(a + b)
print(a * 2)
print(2 in a)


numbers = (10, 20, 10, 30, 40)

print(numbers.count(10))
print(numbers.index(30))

print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))



# Packing
student = "Alex", 21, 90

# Unpacking
name, age, marks = student

print(name)
print(age)
print(marks)