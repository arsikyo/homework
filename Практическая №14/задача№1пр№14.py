import random
import copy

numbers = [
    [random.randint(1, 100) for _ in range(random.randint(2, 5))]
    for _ in range(4)
]

numbers1 = copy.deepcopy(numbers)
#пришлось подсмотреть deepcopy в интернете, чтобы реализовать эту задачу так как я придумал

for k in numbers:
    n = len(k)
    for i in range(n-1):
        for j in range(n-1-i):
            if k[j] > k[j+1]:
                k[j], k[j+1] = k[j+1], k[j]

max_number=numbers[-1][-1]

o = 0
for w in numbers1:
    o += 1
    for f in w:
        if f == max_number:
            d = w.index(max_number)

print(f'Максимальный элемент списка {max_number}, индекс строки {o}, индекс элемента {d}')