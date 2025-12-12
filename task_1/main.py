#Барташевич Матвей
# Ввод строки
s = input("Введите текст: ")

# Гласные и согласные буквы
gl = "аеёиоуыэюя"
sogl = "бвгджзйклмнпрстфхцчшщ"

# Счетчики
g_count = 0
s_count = 0

# Подсчет
for bukva in s:
    if bukva.lower() in gl:
        g_count += 1
    elif bukva.lower() in sogl:
        s_count += 1

# Вывод результатов
print("Длина:", len(s))
print("Гласных:", g_count)
print("Согласных:", s_count)