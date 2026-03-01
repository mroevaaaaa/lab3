col1=str(input("введите первый цвет  "))
col2=str(input("введите второй цвет  "))
a="красный"
b="синий"
c="желтый"
if (col1!=a and col1!=b and col1!=c) or (col2!=a and col2!=b and col2!=c):
    print ('ошибка')
elif (col1==a and col2==b) or (col2==a and col1==b):
    print('фиолетовый')
elif (col1==a and col2==c) or (col2==a and col1==c):
    print('оранжевый')
elif (col1==b and col2==c) or (col2==b and col1==c):
    print('зеленый')
elif col1==col2:
    print('одиннаковые цвета')