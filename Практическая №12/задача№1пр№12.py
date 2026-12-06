n = int(input("Введите число n: "))
odd_numbers_list = []

for num in range(1, n + 1):
    if num % 2 != 0:
        odd_numbers_list = odd_numbers_list + [num]

print(f"Список нечётных чисел от 1 до {n}: {odd_numbers_list}")
