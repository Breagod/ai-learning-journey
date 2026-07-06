# Завдання 1
favorite_films = ["Spider-man", "inception", "The Dark Knight", "The Matrix", "Interstellar"]

print(favorite_films)
print (favorite_films[0])
print (favorite_films[4])

# Завдання 2
numbers =[5, 10, 15, 20, 25]

for number in numbers:
    print (number)

# Завдання 3

numbers.append(30)
numbers.remove(10)
print (numbers)

# Завдання 4

total = 0
for number in numbers:
    total += number
print (f"Сума чисел у списку: {total}")

# Завдання 5
num = 0
for number in numbers:
    if number > num:
        num = number

print (f"Найбільше число у списку {num}")

# Мініпроєкт

grades = [78, 95, 63, 88, 100, 72]
total = 0
max_grade = grades[0]
min_grade = grades[0]

for grade in grades:
    print(f"Оцінка {grade}")

for sum_grades in grades:
    total += sum_grades 

for m_grade in grades:
    if max_grade < m_grade:
        max_grade = m_grade

for mn_grade in grades:
    if min_grade > mn_grade:
        min_grade = mn_grade

print (f"Середня оцінка; {total / len(grades):.2f}, найвища оцінка: {max_grade}, найнижча оцінка: {min_grade}")