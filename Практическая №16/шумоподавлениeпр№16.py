stroke = list(map(str, input(f'Введите строку слов через пробел: ').split()))

stroke = set(stroke)
print(f'Количество уникальных символов: {len(stroke)}')
print(f'Слова в алфавитном порядке: {sorted(stroke)}')
