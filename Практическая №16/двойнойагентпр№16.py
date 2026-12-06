fbi = set(map(str, input(f'Введите имена агентов ЦРУ: ').split()))
mi6 = set(map(str, input(f'Введите имена агентов МИ-6: ').split()))
kgb = set(map(str, input(f'Введите имена агентов КГБ: ').split()))

a = (fbi & mi6) - kgb
print(f'Агенты которые работают в ЦРУ и МИ-6, но не работают в КГБ: {sorted(a)}')