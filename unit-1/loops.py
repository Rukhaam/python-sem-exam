for i in range(1,10):
     if i==9:
          print(i)
          i =i+1
          print(i)
     else:
            print(i)       


arr = [1,2,3,4,5,6,7,8,9]
for num in arr:
     if num==5:
          print(num)
          num = num+1
          print(num)
     else:
            print(num)            
i = 1

while i <= 5:
    print(i)
    i += 1  

num = int(input("Enter a positive number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reverse:", reverse)         



n = 5

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()