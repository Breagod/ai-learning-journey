# Завдання 1

text = "Artificial Intelligence"

print(len(text))

print (f"Перший символ: {text [0]}\nОстаній символ: {text [len(text) - 1]}\nДовжина рядка: {len(text)}")

# Завдання 2
print(f"Перші 10 символів: {text[0:10]}\nОстанні 12 символів: {text[10:22]}\nКожен другий символ: {text[::2]}")

# Завдання 3
name = input("Введіть своє ім'я: ")

print (f"Великими літерами: {name.upper()}\nМалими літерами: {name.lower()}\nКількість символів {len(name)}")

# Завдання 4

sentence = input("Введіть речення: ")

if "Python" in sentence:
    print ("Так, це речення містить слово Python")
    print (sentence.replace("Python", "Ai"))
else:
    print ("Ні, це речення не містить слово Python")

#Завдання 5

words = input("Введи декілька слів через пробіл: ")
split_words = words.split()

for word in split_words:
    print(word)

print(split_words)

# Мініпроєкт 

input_text = input("Введи текст")
words = input_text.split()

print (f"Текст: {input_text}\nКількість слів: {len(words)}\nТекст великими літерами {input_text.upper()}\nТекст маленькими літерами: {input_text.lower()}\nПерше слово: {words[0]}\nОстаннє слово: {words[len(words) - 1]}")
