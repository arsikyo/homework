numbers = [10, 20, 30, 40, 50]
a = int(input('Введите число: '))
i = 0
k = False

for i in range(len(numbers)):
    if i==a:
        print(i)
        k = True
        break
if k==False:
    print(f'Нет такого числа')
