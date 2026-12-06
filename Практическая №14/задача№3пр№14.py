import random

numbers = [
    [random.randint(-100, 100) for _ in range(random.randint(2, 5))]
    for _ in range(4)
]

sorted_numbers = []

print(f'Исходный список: {numbers}')

for i in range(len(numbers)):
    op = []
    for j in range(len(numbers[i])):
        if numbers[i][j]>0:
            op.append(numbers[i][j])
    sorted_numbers.append(op)
print(f'Отсортированный список:{sorted_numbers}')