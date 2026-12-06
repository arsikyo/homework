prices = [1500, 500, 2000, 3500, 1000, 4500]

max_price = max(prices)
min_price = min(prices)
total_sum = sum(prices)
average_price = sum(prices)/len(prices)

print(f'Самый дорогой товар стоит {max_price}')
print(f'Самый дешевый товар стоит {min_price}')
print(f'Общая стоимость всех товаров составляет {total_sum}')
print(f'Средняя цена товара составляет {average_price}')
