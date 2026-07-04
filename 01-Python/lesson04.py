# Завдання 1 
number = 1
while number <= 10:
    print(number)
    number += 1

# Завдання 2
number = 10
while number >= 1:
    print(number)
    number -= 1

# Завдання 3
number = 7
a = 1
for i in range(10):
    i = number * a
    print (i)
    a += 1  

# Завдання 4
number = int(input("Введи число: "))
sum = 0
while number > 0:
    sum = number + sum
    number -= 1
    if number == 0:
        print("Сума чисел від 1 до введеного числа:", sum)

# Завдання 5

logik = True
PASWORD = "1234"
input_password = input("Введіть пароль: ")
while logik == True:
    if input_password == PASWORD:
        print("Ви ввели правильний пароль")
        break
    else:
        print("Ви ввели неправильний пароль")
        input_password = input("Введіть пароль: ")

# Мінічелендж
i = "*"
for j in range (5):
    print (i)
    i += "*"

for i in range(3):
    print(i)
    print (i *10)
