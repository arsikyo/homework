server_a = set(map(str, input(f'Введите данные которые есть на сервере А: ').split()))
server_b = set(map(str, input(f'Введите данные которые есть на сервере В: ').split()))

a = server_a & server_b
b = server_a - server_b

print(f'Общие данные: {a}')
print(f'Потерянные данные: {b}')
