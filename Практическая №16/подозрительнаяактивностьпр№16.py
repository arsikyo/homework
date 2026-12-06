fisrt_set = set(map(str, input(f'Введите логи с первого сервера: ').split()))
second_set = set(map(str, input(f'Введите логи со второго сервера: ').split()))
third_set = set(map(str, input(f'Введите логи с третьего сервера: ').split()))

a = fisrt_set | second_set | third_set
b = fisrt_set & second_set & third_set
c = a - b

print(f'IP-адреса не входящие во все три списка: {sorted(c)}')