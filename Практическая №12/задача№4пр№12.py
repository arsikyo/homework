marks = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
count_five=0
count_two=0

for a in marks:
    if a==5:
        count_five+=1
    elif a==2:
        count_two+=1

print(f'Количество 5 равно {count_five}\nКоличество 2 равно {count_two}')