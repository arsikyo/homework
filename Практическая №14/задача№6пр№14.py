import copy

prices = list(map(int, input(f'Введите цены на предметы: ').split()))

n = len(prices)
prices1 = copy.deepcopy(prices)

for i in range(n-1):
    for j in range(n-1-i):
        if prices[j] > prices[j+1]:
            prices[j], prices[j+1] = prices[j+1], prices[j]

print(f'Сортировка по возрастанию: {prices}')
print(f'Сортировка по убыванию: {prices[::-1]}')
print(f'Оригинальный порядок(от старых к новым): {prices1}')
print(f'Обратный порядок(от новых к старым): {prices1[::-1]}')