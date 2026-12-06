n = int(input('Введите количество строк: '))

all_symbols=[]

for _ in range(n):
    string=input('Введите строку: ')
    all_symbols.extend(list(string))

print(f'Список из всех символов: {all_symbols}')
