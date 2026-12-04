from pathlib import Path
import csv


# ==========================================
# 1. НАСТРОЙКИ ПРОГРАММЫ
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DIR = BASE_DIR / "cleaned"
NORMALIZED_DIR = BASE_DIR / "normalized"

CSV_PATH = BASE_DIR / "normalization_summary.csv"

MIN_TEXT_LENGTH = 50

SERVICE_LINES = [
    "черновик",
    "служебная копия"
]

# Дополнительное задание 1
IGNORE_CASE = True


# ==========================================
# 2. ОЧИСТКА ОДНОЙ СТРОКИ
# ==========================================

def clean_line(line):

    # Заменяем неразрывные пробелы
    line = line.replace("\u00a0", " ")

    # Заменяем табуляцию
    line = line.replace("\t", " ")

    # Удаляем лишние пробелы
    line = " ".join(line.split())

    return line


# ==========================================
# 3. НОРМАЛИЗАЦИЯ ДОКУМЕНТА
# ==========================================

def normalize_text(text):

    clean_lines = []
    seen_lines = set()

    for line in text.splitlines():

        line = clean_line(line)

        # Пропускаем пустые строки
        if not line:
            continue

        # Удаляем служебные пометки
        if line.lower() in SERVICE_LINES:
            continue

        # Определяем способ сравнения дублей
        if IGNORE_CASE:
            comparison_line = line.lower()
        else:
            comparison_line = line

        # Пропускаем повторяющиеся строки
        if comparison_line in seen_lines:
            continue

        seen_lines.add(comparison_line)

        # Сохраняем исходный регистр
        clean_lines.append(line)

    return "\n".join(clean_lines)


# ==========================================
# 4. РАСЧЁТ ПРОЦЕНТА СОКРАЩЕНИЯ
# ==========================================

def calculate_percent(before, after):

    if before == 0:
        return 0

    return round(
        (before - after) / before * 100,
        2
    )


# ==========================================
# 5. ПОИСК ДОКУМЕНТОВ
# ==========================================

print("\n=== НОРМАЛИЗАЦИЯ МЕДИЦИНСКОГО КОРПУСА ===")

if not SOURCE_DIR.is_dir():

    print("Ошибка: папка cleaned не найдена.")

    raise SystemExit(1)


files = sorted(SOURCE_DIR.glob("*.txt"))

print("Найдено документов:", len(files))

if not files:

    print("Ошибка: документы не найдены.")

    raise SystemExit(1)


# ==========================================
# 6. СОЗДАНИЕ ПАПКИ РЕЗУЛЬТАТОВ
# ==========================================

NORMALIZED_DIR.mkdir(exist_ok=True)

print("Папка normalized готова.")


# ==========================================
# 7. ПОДГОТОВКА СТАТИСТИКИ
# ==========================================

summary = []

warnings = []

errors = []

total_before = 0
total_after = 0

empty_documents = 0


# ==========================================
# 8. ОБРАБОТКА ВСЕХ ДОКУМЕНТОВ
# ==========================================

for file_path in files:

    try:

        original_text = file_path.read_text(
            encoding="utf-8"
        )

        normalized_text = normalize_text(
            original_text
        )

        output_path = NORMALIZED_DIR / file_path.name

        output_path.write_text(
            normalized_text,
            encoding="utf-8"
        )

    except (OSError, UnicodeError) as error:

        errors.append(file_path.name)

        print("Ошибка обработки:", file_path.name, error)

        continue

    # Рассчитываем статистику документа

    before = len(original_text)

    after = len(normalized_text)

    removed = before - after

    percent = calculate_percent(before, after)

    total_before += before

    total_after += after

    # Формируем словарь статистики

    document = {
        "source": file_path.name,
        "before": before,
        "after": after,
        "removed": removed,
        "reduction_percent": percent
    }

    summary.append(document)

    # Проверяем пустые документы

    if after == 0:

        empty_documents += 1

    # Дополнительное задание 3
    # Предупреждения о коротких документах

    if after < MIN_TEXT_LENGTH:

        warnings.append(file_path.name)

    print("\nОбработан:", file_path.name)

    print("До обработки:", before)

    print("После обработки:", after)

    print("Удалено символов:", removed)

    print("Сокращение:", percent, "%")


# ==========================================
# 9. ТАБЛИЦА КОРПУСА
# ==========================================

print("\n=== ТАБЛИЦА НОРМАЛИЗАЦИИ ===")

print("-" * 85)

print(
    f"{'Документ':30}"
    f"{'До':>10}"
    f"{'После':>10}"
    f"{'Удалено':>12}"
    f"{'Процент':>12}"
)

print("-" * 85)

for document in summary:

    print(
        f"{document['source']:30}"
        f"{document['before']:>10}"
        f"{document['after']:>10}"
        f"{document['removed']:>12}"
        f"{document['reduction_percent']:>11.2f}%"
    )

print("-" * 85)


# ==========================================
# 10. ОБЩАЯ СТАТИСТИКА
# ==========================================

print("\n=== ОБЩАЯ СТАТИСТИКА ===")

print("Найдено документов:", len(files))

print("Обработано документов:", len(summary))

print("Общий объём до:", total_before)

print("Общий объём после:", total_after)

print(
    "Удалено символов:",
    total_before - total_after
)

print(
    "Сокращение корпуса:",
    calculate_percent(total_before, total_after),
    "%"
)


# ==========================================
# 11. ПРОВЕРКА КАЧЕСТВА
# ==========================================

print("\n=== ПРОВЕРКА КАЧЕСТВА ===")

print("Пустых документов:", empty_documents)

print("Коротких документов:", len(warnings))

print("Ошибок обработки:", len(errors))

if warnings:

    print("\nСписок предупреждений:")

    for filename in warnings:

        print(
            filename,
            "— менее 50 символов"
        )

else:

    print("Короткие документы не обнаружены.")


# ==========================================
# 12. ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ 2
# СОХРАНЕНИЕ CSV-ОТЧЁТА
# ==========================================

with CSV_PATH.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as csv_file:

    writer = csv.DictWriter(

        csv_file,

        fieldnames=[
            "source",
            "before",
            "after",
            "removed",
            "reduction_percent"
        ]

    )

    writer.writeheader()

    writer.writerows(summary)


print("\nCSV-отчёт сохранён:", CSV_PATH.name)


# ==========================================
# 13. ЗАВЕРШЕНИЕ ПРОГРАММЫ
# ==========================================

if (
    empty_documents == 0
    and not errors
    and not warnings
):

    print("\nТехническая проверка пройдена.")

    print("Корпус подготовлен к чанкингу.")

else:

    print("\nОбнаружены проблемы.")

    print("Необходимо проверить документы.")


print("\n=== НОРМАЛИЗАЦИЯ ЗАВЕРШЕНА ===")