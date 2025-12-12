#Барташевич Матвей
# Читаем исходный файл
with open("text.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Создаем новый файл
with open("output.txt", "w", encoding="utf-8") as f:
    for line in lines:
        if len(line.strip()) > 5:
            f.write(line)

# Вывод
print("Файл output.txt создан!")