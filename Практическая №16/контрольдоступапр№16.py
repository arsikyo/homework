allowed = [10, 20, 30]
allowed = set(allowed)

allowed_input = list(map(int, input(f'Введите ID которые надо добавить в разрешённые: ').split()))
for k in allowed_input:
    if k in allowed:
        print(f'{k} - OK')
    else:
        print(f'{k} - ADDED')
        allowed.add(k)
