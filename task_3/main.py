#Барташевич Матвей
# Открываем файл для чтения
file = open("text.txt", "r", encoding="utf-8")

# Читаем весь текст из файла
text = file.read()

# Закрываем файл
file.close()

# Разбиваем текст на слова (по пробелам)
words = text.split()

# Считаем количество слов
word_count = len(words)

# Выводим результат
print("Количество слов в файле:", word_count)