numbers = input().split()
numbers_list = []

for i in numbers:
    numbers_list.append(int(i))

pairs_count = 0

for k in numbers_list:
    pairs_count += numbers_list.count(k) - 1

print(pairs_count//2)
