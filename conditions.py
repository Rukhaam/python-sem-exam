a = 10
b = 20

maximum = a if a > b else b

print("Maximum:", maximum)


##example of if else statement
age  = int(input("enter your age: "))

if age>=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")    

##ex-2
val = int(input("Enter a number: "))
if val%2==0:
    print('even no')
else:
    print('odd no')   



a = 10
b = 50
c = 30

if a >= b:
    if a >= c:
        print("Largest:", a)
    else:
        print("Largest:", c)
else:
    if b >= c:
        print("Largest:", b)
    else:
        print("Largest:", c)


marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")        