import random

numbers = [
    [random.randint(1, 100) for _ in range(random.randint(2, 5))]
    for _ in range(4)
]

n = 0
k = 0
p = 0
o = 0
y = [0, 0]
q = True

for i in numbers:
    print(f'Сумма всех элементов в строке №{n} списка равна {sum(i)}')
    n += 1

for j in numbers:
    k += sum(j)
print(f'Общая сумма всех элементов списка равна {k}')

for h in numbers:
    o = sum(h)
    if q == True:
        y[0] = p
        y[1] = o
        q = False
        p += 1
    if y[1] < 0:
        y[0] = p
        y[1] = o
print(f'Строка с максимальной суммой элементов №{y[0]}')