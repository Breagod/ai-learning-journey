# Завдання 1
name = 'Den'
age = 20
height = 1.79
student = True

# Завдання 2
print(f"name: {type(name)}")
print(type(age))
print(type(height))
print(type(student))

# Завдання 3
a = 15
b = 4
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)

# Завдання 4
name = input("Як тебе звати? ")
age = int(input("Скільки тобі років? "))
height = float(input("Який твій зріст? "))
print("Привіт, " + name + "! Тобі " + str(age) + " років і твій зріст " + str(height) + " м.")

# Завдання 5
curent_year = 2026
input_year = int(input("Введи рік народження: "))
age = curent_year - input_year
print("Тобі " + str(age) + " років.")

#  Мінічеленж
curent_year = 2026 

name = input("Як тебе звати? ")
second_name = input("Яке твоє прізвище? ")
year_of_birth = int(input("В якому році ти народився? "))
height = float(input("Який твій зріст? "))
weight = float(input("Яка твоя вага? "))

age = curent_year - year_of_birth
BMI = weight / (height ** 2)

print("="*20)
print("Профіль користувача")
print("="*20)

print(f"Ім'я: {name}")
print(f"Прізвище: {second_name}")
print(f"Вік: {age} років")
print(f"Зріст: {height} м")
print(f"Вага: {weight} кг")
print(f"Індекс маси тіла: {BMI:.2f}")
