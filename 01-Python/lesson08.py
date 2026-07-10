# Завдання 1

student = {
    "name": "Den",
    "age": 20,
    "course": 3
}

for key, value in student.items():
    print(value)

# Завдання 2

student["city"] = "Mykolaiv"
student["course"] = 4

print (student)

# Завдання 3

input_name = input("Введіть своє ім'я: ")
input_age = int(input("Введіть всій вік: "))
input_city = input("Введіть всвоє місто: ")

persona = {
    "name": input_name,
    "age": input_age,
    "city": input_city
}

print(persona)

# Завдання 4

for key, value in persona.items():
    print(f"{key}: {value}")

# Завдання 5

print(persona.get("phone", "Не вказано"))

# Мінічеленж

user = {
    "name": "Deb",
    "age": 20,
    "height": 1.79,
    "weight": 65
}

user["bmi"] = user["weight"]/user["height"]**2

for key, value in user.items():
    print(f"{key}: {value}")

# Мінічеленж

grades = {
    "Math": 90,
    "Python": 100,
    "English": 75,
    "Physics": 82
}   
item = 0
max_evaluation = "dsadsada"
for key, value in grades.items():
    if value > grades["Math"]:
        max_evaluation = key
        grades["Math"] = value
print(f"Найвища оцінка за предмет: {max_evaluation}")