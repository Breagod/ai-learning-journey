# Завдання 1
age = int(input("Скільки тобі років? "))

if age >= 18:
    print ('Доступ дозволено')
else: 
    print ('Доступ заборонено')


# Завдання 2
number = int(input("Введи число: "))

if number > 0:
    print("Число додатнє")
elif number < 0:
    print("Число від'ємне")
else:
    print("Число дорівнює нулю")

# Завдання 3
evaluation = int(input("Введи оцінку (0-100): "))
if evaluation >= 90 and evaluation <= 100:
    print("A")
elif evaluation >= 75 and evaluation < 90:
    print("B")
elif evaluation >= 60 and evaluation < 75:
    print("C")
elif evaluation < 60 and evaluation >= 0:
    print("F")
else:
    print("Невірна оцінка")

# Завдання 4
LOGIN = "admin"
PASSWORD = "12345"

user_login = input("Введи логін: ")
user_password = input("Введи пароль: ")

if user_login == LOGIN and user_password == PASSWORD:
    print("Вхід виконано")
else:
    print("Неправильний логін або пароль")

# Завдання 5
curent_year = 2026 

name = input("Як тебе звати? ")
year_of_birth = int(input("В якому році ти народився? "))
height = float(input("Який твій зріст? "))
weight = float(input("Яка твоя вага? "))

age = curent_year - year_of_birth
bmi = weight / (height ** 2)

print("=" * 20)
print("Профіль користувача")
print("=" * 20)

print(f"Ім'я: {name}")
print(f"Вік: {age} років")
print(f"Індекс маси тіла: {bmi:.2f}")

if bmi < 18.5:
    print("Недостатня вага")
elif 18.5 <= bmi < 25:
    print("Нормальна вага")
elif 25 <= bmi < 30:
    print("Надлишкова вага")
elif bmi >= 30:
    print("Ожиріння")
else:
    print("Помилка у розрахунку BMI")

# Мінічелендж
secret_number = 7 

user_number = int(input("Вгадай секретне число (від 1 до 10): "))
if user_number == secret_number:
    print("Вітаю! Ти вгадав секретне число!")
elif user_number < secret_number:
    print("Твоє число менше за секретне число. Спробуй ще раз!")
elif user_number > secret_number:
    print("Твоє число більше за секретне число. Спробуй ще раз!")   
else:
    print("Помилка у введенні числа.")