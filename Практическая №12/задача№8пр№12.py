import random

a=[]
a = random.sample(range(1, 100), 5)

print(a)

min_index=a.index(min(a))

a[0], a[min_index] = a[min_index], a[0]

print(a)