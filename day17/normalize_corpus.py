# Задание 1. Удаление пробелов по краям

print("=== Задание 1. strip() ===")

text = "    Острый бронхит    "

print("До обработки:", repr(text))
print("После обработки:", repr(text.strip()))

# Задание 2. Замена табуляции

print("\n=== Задание 2. Табуляция ===")

text = "Кашель\tОдышка\tТемпература"

print("До обработки:", repr(text))

text = text.replace("\t", " ")

print("После обработки:", repr(text))

# Задание 3. Лишние пробелы внутри строки

print("\n=== Задание 3. Лишние пробелы ===")

text = "Общий    анализ     крови"

print("До обработки:", repr(text))

words = text.split()

cleaned_text = " ".join(words)

print("После обработки:", repr(cleaned_text))

# Задание 4. Функция очистки строки

def clean_line(line):
    line = line.strip()
    line = line.replace("\t", " ")
    line = " ".join(line.split())

    return line


print("\n=== Задание 4. clean_line() ===")

text = "    Артериальное\t  давление     пациента    "

print("До обработки:", repr(text))
print("После обработки:", repr(clean_line(text)))

# Задание 5. Разделяем документ на строки

print("\n=== Задание 5. splitlines() ===")

text = """ОСТРЫЙ БРОНХИТ

    Основной симптом — кашель.

    Диагностика\tи    лечение.

Необходимо учитывать противопоказания."""

lines = text.splitlines()

print("Список строк:")
print(lines)

print("Количество строк:", len(lines))

# Задание 6. Удаляем пустые строки

print("\n=== Задание 6. Пустые строки ===")

clean_lines = []

for line in lines:

    line = clean_line(line)

    if line != "":
        clean_lines.append(line)

print("Очищенный список:", clean_lines)

print("Количество строк до:", len(lines))
print("Количество строк после:", len(clean_lines))

# Задание 7. Объединяем очищенные строки

print("\n=== Задание 7. Сборка текста ===")

cleaned_text = "\n".join(clean_lines)

print(cleaned_text)

# Задание 8. Сравниваем документы

print("\n=== Задание 8. Сравнение ===")

print("\nИСХОДНЫЙ ТЕКСТ:")
print(text)

print("\nОЧИЩЕННЫЙ ТЕКСТ:")
print(cleaned_text)

# Задание 9. Удаление точных дублей

print("\n=== Задание 9. Удаление дублей ===")

lines = [
    "Острый бронхит",
    "Основной симптом — кашель.",
    "Основной симптом — кашель.",
    "Необходимо учитывать противопоказания."
]

unique_lines = []

for line in lines:
    if line not in unique_lines:
        unique_lines.append(line)

print("Исходный список:")
print(lines)

print("Список без дублей:")
print(unique_lines)

print("Строк до обработки:", len(lines))
print("Строк после обработки:", len(unique_lines))

# Задание 10. Проверяем сохранение порядка

print("\n=== Задание 10. Сохранение порядка ===")

print("Исходный порядок:")

for line in lines:
    print(line)

print("\nПорядок после удаления дублей:")

for line in unique_lines:
    print(line)

    # Задание 11. Сравнение без учёта регистра

print("\n=== Задание 11. Сравнение регистра ===")

word1 = "Бронхит"
word2 = "бронхит"

print("Первая строка:", word1)
print("Вторая строка:", word2)

print("Обычное сравнение:", word1 == word2)

print(
    "Сравнение через lower():",
    word1.lower() == word2.lower()
)

print("Исходные строки:", word1, word2)

# Задание 12. Список служебных строк

print("\n=== Задание 12. Служебные строки ===")

service_lines = [
    "черновик",
    "служебная копия"
]

print("Список служебных строк:")

for line in service_lines:
    print(line)

    # Задание 13. Удаляем служебные строки

print("\n=== Задание 13. Проверка lower() ===")

lines = [
    "АРТЕРИАЛЬНАЯ ГИПЕРТЕНЗИЯ",
    "ЧЕРНОВИК",
    "Контроль артериального давления.",
    "Служебная копия",
    "Необходимо учитывать противопоказания."
]

clean_lines = []

for line in lines:

    if line.lower() not in service_lines:
        clean_lines.append(line)

    else:
        print("Удалена служебная строка:", line)

print("\nТекст после обработки:")

for line in clean_lines:
    print(line)

    # Задание 14. Проверяем сохранение полезного текста

print("\n=== Задание 14. Сохранение полезных строк ===")

lines = [
    "Черновик",
    "Черновик медицинского заключения требует проверки.",
    "СЛУЖЕБНАЯ КОПИЯ",
    "Служебная копия заключения хранится в архиве.",
    "Необходимо учитывать противопоказания."
]

clean_lines = []

for line in lines:

    line = clean_line(line)

    if line.lower() not in service_lines:
        clean_lines.append(line)

    else:
        print("Удалено:", line)

print("\nСохранённые строки:")

for line in clean_lines:
    print(line)

    # Задание 15. Универсальная функция нормализации

def normalize_text(text):

    normalized_lines = []
    seen_lines = set()

    for line in text.splitlines():

        # Очищаем строку
        line = clean_line(line)

        # Пропускаем пустые строки
        if not line:
            continue

        # Удаляем служебные пометки
        if line.lower() in service_lines:
            continue

        # Удаляем точные дубли
        if line in seen_lines:
            continue

        seen_lines.add(line)
        normalized_lines.append(line)

    return "\n".join(normalized_lines)

# Задание 16. Проверка normalize_text()

print("\n=== Задание 16. Проверка функции ===")

test_text = """
ОСТРЫЙ БРОНХИТ

    Основной симптом — кашель.

Основной симптом — кашель.

ЧЕРНОВИК

Диагностика\t  и лечение.

Необходимо учитывать противопоказания.
"""

normalized = normalize_text(test_text)

print("Исходный текст:")
print(test_text)

print("\nНормализованный текст:")
print(normalized)

# Задание 17. Проверка повторной нормализации

print("\n=== Задание 17. Повторная проверка ===")

normalized_again = normalize_text(normalized)

print(
    "Результаты совпадают:",
    normalized == normalized_again
)

# Задание 17. Проверка пустого текста

print("\n=== Задание 17. Пустой текст ===")

empty_text = "     "

result = normalize_text(empty_text)

print("До обработки:", repr(empty_text))
print("После обработки:", repr(result))
print("Результат пустой:", result == "")

# Задание 18. Измеряем объём текста

print("\n=== Задание 18. До и после ===")

before = len(test_text)
after = len(normalize_text(test_text))

print("До обработки:", before, "символов")
print("После обработки:", after, "символов")

# Задание 19. Количество удалённых символов

print("\n=== Задание 19. Разница ===")

removed_chars = before - after

print("Удалено символов:", removed_chars)

# Задание 20. Процент сокращения

print("\n=== Задание 20. Процент сокращения ===")

if before > 0:

    percent = (before - after) / before * 100

    print("Сокращение текста:", round(percent, 2), "%")

else:

    print("Исходный текст пустой.")

    # ==========================================
# Задания 21–24. Нормализация медицинского корпуса
# ==========================================

from pathlib import Path

print("\n=== НОРМАЛИЗАЦИЯ МЕДИЦИНСКОГО КОРПУСА ===")

# Определяем пути к папкам
BASE_DIR = Path(__file__).parent

CLEANED_DIR = BASE_DIR / "cleaned"
NORMALIZED_DIR = BASE_DIR / "normalized"

# Создаём папку для результатов
NORMALIZED_DIR.mkdir(exist_ok=True)

# Находим все текстовые документы
files = list(CLEANED_DIR.glob("*.txt"))

print("Найдено документов:", len(files))

# Общая статистика
total_before = 0
total_after = 0

# Обрабатываем каждый документ
for file_path in files:

    # Читаем исходный документ
    original_text = file_path.read_text(encoding="utf-8")

    # Нормализуем текст
    normalized_text = normalize_text(original_text)

    # Сохраняем результат
    output_path = NORMALIZED_DIR / file_path.name

    output_path.write_text(
        normalized_text,
        encoding="utf-8"
    )

    # Считаем объём
    before = len(original_text)
    after = len(normalized_text)

    total_before += before
    total_after += after

    print("\nДокумент:", file_path.name)
    print("До обработки:", before)
    print("После обработки:", after)
    print("Удалено:", before - after)

# Итоговая статистика
print("\n=== ИТОГОВАЯ СТАТИСТИКА ===")

print("Количество документов:", len(files))
print("Общий объём до:", total_before)
print("Общий объём после:", total_after)
print("Удалено символов:", total_before - total_after)

if total_before > 0:

    percent = (
        (total_before - total_after)
        / total_before * 100
    )

    print("Сокращение корпуса:", round(percent, 2), "%")

print("\nНормализация корпуса завершена!")

# ==========================================
# Задание 29. Очистка учебной инструкции
# ==========================================

print("\n=== Задание 29. Очистка инструкции ===")

test_dir = BASE_DIR / "test_documents"

input_path = test_dir / "dirty_instruction.txt"
output_path = test_dir / "clean_instruction.txt"

# Читаем исходную инструкцию
original_text = input_path.read_text(encoding="utf-8")

# Добавляем тестовую табуляцию, если её нет
if "\t" not in original_text:
    original_text = "\t" + original_text
    input_path.write_text(original_text, encoding="utf-8")

# Нормализуем текст
normalized_text = normalize_text(original_text)

# Сохраняем очищенную инструкцию
output_path.write_text(
    normalized_text,
    encoding="utf-8"
)

# Сравниваем документы
print("\nИСХОДНАЯ ИНСТРУКЦИЯ:")
print(original_text)

print("\nОЧИЩЕННАЯ ИНСТРУКЦИЯ:")
print(normalized_text)

# Рассчитываем статистику
before = len(original_text)
after = len(normalized_text)

print("\nДо обработки:", before, "символов")
print("После обработки:", after, "символов")
print("Удалено символов:", before - after)

if before > 0:
    percent = (before - after) / before * 100
    print("Сокращение:", round(percent, 2), "%")

print("Очищенный файл сохранён:", output_path.name)