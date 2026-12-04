a=10
b=20
print(a,b)
a,b= b,a
print(a,b)

x,y,z =10,20,30
print(x,y,z)
#class int as type
print(type(x))

#class float as type
print(type(y))
#complex class as type
c=2+4j
print(c,type(c))

numbers = [10, 20, 30, 40]

print(20 in numbers)
print(50 not in numbers)

name = "Python"

print("Py" in name)


a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)
print(a is b)
print(a is c)


a = "25"
b = "3.14"
c = 10
d = 9.9

print(int(a))       # 25
print(float(b))     # 3.14
print(str(c))       # "10"
print(int(d))       # 9
print(bool(0))      # False
print(list("ABC"))  # ['A', 'B', 'C']