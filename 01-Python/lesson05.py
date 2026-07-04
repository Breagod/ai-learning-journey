def hello():
    return "Hello, World!"

x = hello()
print (x * 3)

def greet (name):
    return f"Hello, {name}!"

print (greet("Den"))

def square (number):
    return number ** 2

print (square(8))

def bmi (weight, height):
    return weight / (height ** 2)

print (f"{bmi(70, 1.75):.2f}")

def is_adult (age):
    if age >= 18:
        return True
    else:
        return False

print (is_adult(20))


def calculate_age():
    birth_year = int(input("Введи свій рік народження: "))
    current_year = 2026
    age = current_year - birth_year
    return age
def calculate_bmi():
    weight = float(input("Введи свою вагу (кг): "))
    height = float(input("Введи свій зріст (м): "))
    return weight / (height ** 2)
def print_user_profile():
    name = input("Введи своє ім'я: ")
    age = calculate_age()
    bmi_value = calculate_bmi()
    
    print("=" * 20)
    print("Профіль користувача")
    print("=" * 20)
    print(f"Ім'я: {name}")
    print(f"Вік: {age} років")
    print(f"BMI: {bmi_value:.2f}")

print (print_user_profile())