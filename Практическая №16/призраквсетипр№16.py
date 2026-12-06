f_set = set(map(int, input(f'Введите ID сотрудников из первого отдела: ').split()))
s_set = set(map(int, input(f'Введите ID сотрудников из второго отдела: ').split()))
t_set = set(map(int, input(f'Введите ID сотрудников из третьего отдела: ').split()))

n=0
a = set()
for k in range(11):
    a.add(n)
    n+=1

b = f_set | s_set | t_set
c = a - b

print(f'Сотрудники не посетившие ни один из отделов: {sorted(c)}')