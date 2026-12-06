a=str(input('Введите слово: '))

b=list(a)
c=b[::-1]

if b==c:
    print(f'Это палиндром')
else:
    print(f'Это не палиндром')
    