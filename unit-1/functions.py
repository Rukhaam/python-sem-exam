def namePrinter(name):
    print(f"Hello, {name}!")

namePrinter('Alice')    


def even_number_printer(n):
  for num in n:
        if num % 2 == 0:
            print('the even number is:', num)
        else :
            continue


even_number_printer([10,20,11,2,3,4,5])



def addition_calc(a,b):
      return a+b


print('the addition of two numbers is:', addition_calc(10,20))


##reference and value


def change(x):
    x = x + 10
    print("Inside:", x)

a = 5

change(a)
print("Outside:", a)

def change(numbers):
    numbers.append(40)

values = [10, 20, 30]

change(values)
print(values)

##copy  share
def change(numbers):
    numbers = [100, 200]

values = [10, 20, 30]

change(values)

print(values)


def addition_using_recursion(n):
    if n==0:
        return 0
    else:
        return n + addition_using_recursion(n-1)

print('the addition of numbers from 1 to 5 is:', addition_using_recursion(5))    


def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

n = int(input("Enter a non-negative number: "))

if n < 0:
    print("Invalid input")
else:
    print("Factorial:", factorial(n))


##tail recursion

def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))    



#non-tail recursion

def factorial(n, result=1):
    if n <= 1:
        return result

    return factorial(n - 1, result * n)

print(factorial(5))