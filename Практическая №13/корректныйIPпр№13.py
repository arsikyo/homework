ipp=input('Введите IP-адрес: ')
k=0

parts=ipp.split('.')
for part in parts:
    part=int(part)
    if part<=255:
        k+=1

if k==4:
    print('ДА')
else:
    print('НЕТ')