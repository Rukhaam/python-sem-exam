def modify(numbers):
    numbers.append(40)
    numbers[0] = 100
values = [10, 20, 30]
modify(values)
print(values)


def modify(numbers):
    numbers.append(40)
    print("Inside:", numbers)

values = [10, 20, 30]
modify(values.copy())
print("Outside:", values)

def calculate_sum(numbers):
    total = 0

    for num in numbers:
        total += num

    return total

values = [10, 20, 30, 40]
print("Sum:", calculate_sum(values))



def get_even(numbers):
    result = []

    for num in numbers:
        if num % 2 == 0:
            result.append(num)

    return result

values = [1, 2, 3, 4, 5, 6]
even_numbers = get_even(values)
print(even_numbers)


def squares(n):
    result = []

    for i in range(1, n + 1):
        result.append(i ** 2)

    return result

print(squares(5))


def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i

    return -1

numbers = [50, 10, 40, 20, 30]
target = 20

result = linear_search(numbers, target)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)


def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1

    while low <= high:
        mid = (low + high) // 2

        if numbers[mid] == target:
            return mid

        elif numbers[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

numbers = [10, 20, 30, 40, 50, 60, 70]
result = binary_search(numbers, 60)
print("Index:", result)

nums = [1,4,2,3,6,5]
res= sorted(nums)
print(res)


names = ["David", "Al", "John", "Christopher"]
names.sort(key=len)
print(names)


students = [
    {"name": "Alex", "marks": 80},
    {"name": "John", "marks": 95},
    {"name": "David", "marks": 70}
]

students.sort(
    key=lambda student: student["marks"],
    reverse=True
)

print(students)


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for value in row:
        print(value, end=" ")

    print()

