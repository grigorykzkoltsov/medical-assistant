from pathlib import Path

# Указываем путь к папке корпуса
corpus_dir = Path(__file__).resolve().parent / "corpus"

# Задание 4. Находим все TXT-файлы
files = list(corpus_dir.glob("*.txt"))
print(files)

# Задание 5. Выводим количество найденных файлов
print("Найдено документов:", len(files))

# Задание 6. Выводим имена документов
print("Список документов:")

for file_path in files:
    print(file_path.name)

# Задание 7. Читаем один медицинский документ
print("\nСодержимое первого документа:")

text = files[0].read_text(encoding="utf-8")
print(text)

# Задание 8. Читаем все документы
documents = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    documents.append(text)

print("\nКоличество прочитанных документов:", len(documents))

# Задание 9. Сохраняем источник и текст документа
documents = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")

    document = {
        "source": file_path.name,
        "text": text
    }

    documents.append(document)

print("\nПример документа:")
print(documents[0])

print("\nИсточник:", documents[0]["source"])

# Задание 10. Обнаруживаем пустые документы
print("\nПроверка пустых документов:")

for document in documents:
    if document["text"].strip() == "":
        print("Обнаружен пустой документ:", document["source"])

        # Задание 11. Определяем размер каждого документа
print("\nРазмеры документов:")

for document in documents:
    chars = len(document["text"])
    print(document["source"], "—", chars, "символов")

    # Задание 12. Проверяем слишком короткие документы
print("\nПроверка коротких документов:")

for document in documents:
    if len(document["text"]) < 50:
        print("Предупреждение: короткий документ", document["source"])

        # Задание 13. Удаляем лишние пробелы
print("\nПроверка удаления пробелов:")

test_line = "    Острый бронхит    "

print("До очистки:", repr(test_line))

# Задание 14. Удаляем пустые строки
print("\nОчистка первого документа:")

text = documents[0]["text"]
lines = text.splitlines()

clean_lines = []

for line in lines:
    clean_line = line.strip()

    if clean_line != "":
        clean_lines.append(clean_line)

cleaned_text = "\n".join(clean_lines)

print("Количество строк до очистки:", len(lines))
print("Количество строк после очистки:", len(clean_lines))

print("\nОчищенный документ:")
print(cleaned_text)

# Задание 15. Функция очистки текста
def clean_text(text):
    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = line.strip()

        if line != "":
            clean_lines.append(line)

    return "\n".join(clean_lines)


# Проверяем функцию на всех документах
print("\nРезультаты очистки корпуса:")

for document in documents:
    original_text = document["text"]
    cleaned_text = clean_text(original_text)

    print(document["source"])
    print("До очистки:", len(original_text), "символов")
    print("После очистки:", len(cleaned_text), "символов")
    print()

    # Задание 16. Создаём папку для очищенных документов
cleaned_dir = Path(__file__).resolve().parent / "cleaned"
cleaned_dir.mkdir(exist_ok=True)

print("\nПапка cleaned создана")

# Задание 17. Сохраняем очищенные документы
print("\nСохранение документов:")

for document in documents:
    cleaned_text = clean_text(document["text"])

    if cleaned_text == "":
        print("Пропущен пустой файл:", document["source"])
        continue

    output_path = cleaned_dir / document["source"]

    output_path.write_text(cleaned_text, encoding="utf-8")

    print("Сохранён:", document["source"])