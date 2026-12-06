import random

numbers = [
    [random.randint(1, 100) for _ in range(random.randint(2, 5))]
    for _ in range(4)
]

t = 0
w = 1
g = 0
e = []
h = 0
found = int(input(f'Введите число для поиска от 1 до 100: '))
if 0 < found < 101:
    for i in numbers:
        for j in i:
            if j == found:
                e.extend([h, j])
        h+=1
    g = len(e)
    for y in range(g//2):
        print(f'Число {found} встречается в строке {e[t]}, индекс числа в строке {e[w]}')
        t += 2
        w += 2
    if e == []:
        print(f'Искомое число не обнаружено.')
else:
    print(f'Вы ввели некорекктное число.')