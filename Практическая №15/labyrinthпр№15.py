labyrinth=input('Введите строку лабиринта: ')
hp=100

for n in range(0, 25, 5):
    print(labyrinth[n:n+5])

entrance_i = labyrinth.index('н')
exit_i = labyrinth.index('ф')
entrance_r = entrance_i//5
entrance_c = entrance_i%5
exit_r = exit_i//5
exit_c = exit_i%5
print(f'Вход в лабиринт находится: строчка {entrance_r+1}, столбец {entrance_c+1}')
print(f'Вход в лабиринт находится: строчка {exit_r+1}, столбец {exit_c+1}')

distance = abs(entrance_r - entrance_c) + abs(exit_r - exit_c)
coin_count = labyrinth.count('м')
print(f'В лабиринте 🟡x{coin_count}')

enemy = labyrinth.count('з')
trap = labyrinth.count('л')
hp=hp-(enemy*50)-(trap*10)
print('Оставшееся здоровье: ', end='')
for _ in range(10):
    if hp>0:
        print('♥', end='')
        hp-=10
    else:
        print('♡', end='')
        print('')

emoji_hub = (labyrinth.replace('0', '⬜')
             .replace('1', '⬛')
             .replace('л', '🔷')
             .replace('м', '🟡')
             .replace('ф', '🟫')
             .replace('з', '🐷')
             .replace('н', '⭐'))

for i in range(0, 25, 5):
    print(emoji_hub[i:i+5])
