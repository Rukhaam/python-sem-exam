import random

print(random.random())
print(random.randint(1, 10))
print(random.randrange(1, 10)) #bnot included [1, 10)
print(random.uniform(1, 5))

numbers = [10, 20, 30, 40]

print(random.choice(numbers))

random.shuffle(numbers)
print(numbers)