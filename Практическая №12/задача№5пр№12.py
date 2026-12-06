data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

first_three=data[:3]
last_three=data[-3:]
reversed_list=data[::-1]
index=data[1::2]

print(f'Список с первыми тремя числами: {first_three}\nСписок с последними тремя числами: {last_three}\nСписок в обратном порядке: {reversed_list}\nСписок состоящий только из нечетных индексов списка: {index}')