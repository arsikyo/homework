N = int(input(f'Введите количество предметов, которое игрок может унести с собой: '))
value = list(map(int, input(f'Введите ценность всех найденный предметов: ').split()))

n = len(value)

for i in range(n-1):
    for j in range(n-1-i):
        if value[j] > value[j+1]:
            value[j], value[j+1] = value[j+1], value[j]

value = value[::-1]
value = value[:N]
print(f'Максимально возможная суммарная ценность предметов которые можно взять равна: {sum(value)}')