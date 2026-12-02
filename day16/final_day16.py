from pathlib import Path
import csv


# ==========================================
# 1. НАСТРОЙКА ПУТЕЙ
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

CORPUS_DIR = BASE_DIR / "corpus"
CLEANED_DIR = BASE_DIR / "cleaned"

CSV_PATH = BASE_DIR / "corpus_summary.csv"

MIN_TEXT_LENGTH = 50


# ==========================================
# 2. КАТЕГОРИИ МЕДИЦИНСКИХ ДОКУМЕНТОВ
# ==========================================

CATEGORIES = {
    "acute_bronchitis.txt": "Пульмонология",
    "bronchial_asthma.txt": "Пульмонология",
    "arterial_hypertension.txt": "Кардиология",
    "acute_tonsillitis.txt": "Оториноларингология",
    "low_back_pain.txt": "Неврология",
    "acute_cystitis.txt": "Урология"
}


# ==========================================
# 3. ФУНКЦИЯ ОЧИСТКИ ТЕКСТА
# ==========================================

def clean_text(text):

    lines = text.splitlines()

    clean_lines = []

    for line in lines:

        line = line.strip()

        if line != "":
            clean_lines.append(line)

    return "\n".join(clean_lines)


# ==========================================
# 4. ПОИСК МЕДИЦИНСКИХ ДОКУМЕНТОВ
# ==========================================

print("\n=== ПОДГОТОВКА МЕДИЦИНСКОГО КОРПУСА ===")

if not CORPUS_DIR.exists():

    print("Ошибка: папка corpus не найдена.")

    raise SystemExit

files = sorted(CORPUS_DIR.glob("*.txt"))

print("Найдено файлов:", len(files))


# ==========================================
# 5. СОЗДАНИЕ ПАПКИ CLEANED
# ==========================================

CLEANED_DIR.mkdir(exist_ok=True)

print("Папка cleaned готова.")


# ==========================================
# 6. ЧТЕНИЕ И ПРОВЕРКА ДОКУМЕНТОВ
# ==========================================

documents = []

for file_path in files:

    try:

        text = file_path.read_text(encoding="utf-8")

    except (OSError, UnicodeError) as error:

        print("Ошибка чтения:", file_path.name, error)

        continue

    # Проверяем пустые документы

    if text.strip() == "":

        print("Пустой документ пропущен:", file_path.name)

        continue

    # Очищаем текст

    cleaned_text = clean_text(text)

    if cleaned_text == "":
        print("Документ пропущен после очистки:", file_path.name)
        continue

    # Получаем категорию

    category = CATEGORIES.get(
        file_path.name,
        "Без категории"
    )

    # Формируем словарь документа

    document = {

        "source": file_path.name,

        "text": cleaned_text,

        "category": category

    }

    documents.append(document)

    # Сохраняем очищенный документ

    output_path = CLEANED_DIR / file_path.name

    output_path.write_text(
        cleaned_text,
        encoding="utf-8"
    )

    print("Обработан:", file_path.name)


# ==========================================
# 7. ПРОВЕРКА КОЛИЧЕСТВА ДОКУМЕНТОВ
# ==========================================

print("\n=== РЕЗУЛЬТАТ ОБРАБОТКИ ===")

print("Успешно обработано документов:", len(documents))

if not documents:

    print("Нет документов для дальнейшей обработки.")

    raise SystemExit


# ==========================================
# 8. СТАТИСТИКА ДОКУМЕНТОВ
# ==========================================

total_chars = 0

print("\n=== РАЗМЕРЫ ДОКУМЕНТОВ ===")

for document in documents:

    chars = len(document["text"])

    total_chars += chars

    print(
        document["source"],
        "—",
        chars,
        "символов"
    )

    # Предупреждение для коротких документов

    if chars < MIN_TEXT_LENGTH:

        print(
            "Предупреждение: короткий документ:",
            document["source"]
        )


# ==========================================
# 9. ОБЩАЯ СТАТИСТИКА
# ==========================================

average_chars = total_chars / len(documents)

print("\n=== ОБЩАЯ СТАТИСТИКА ===")

print("Количество документов:", len(documents))

print("Общий объём корпуса:", total_chars, "символов")

print("Средняя длина документа:", round(average_chars, 2))


# ==========================================
# 10. САМОЕ ДЛИННОЕ И КОРОТКОЕ
# ==========================================

longest = max(
    documents,
    key=lambda document: len(document["text"])
)

shortest = min(
    documents,
    key=lambda document: len(document["text"])
)

print("\nСамый длинный документ:", longest["source"])

print("Самый короткий документ:", shortest["source"])


# ==========================================
# 11. ТАБЛИЦА МЕДИЦИНСКОГО КОРПУСА
# ==========================================

print("\n=== ТАБЛИЦА КОРПУСА ===")

print("-" * 85)

print(
    f"{'Документ':30}"
    f"{'Категория':25}"
    f"{'Символов':>12}"
)

print("-" * 85)

for document in documents:

    print(
        f"{document['source']:30}"
        f"{document['category']:25}"
        f"{len(document['text']):>12}"
    )

print("-" * 85)


# ==========================================
# 12. СОХРАНЕНИЕ СТАТИСТИКИ В CSV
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
            "category",
            "characters"
        ]

    )

    writer.writeheader()

    for document in documents:

        writer.writerow({

            "source": document["source"],

            "category": document["category"],

            "characters": len(document["text"])

        })


print("\nCSV-отчёт сохранён:", CSV_PATH.name)


# ==========================================
# 13. ЗАВЕРШЕНИЕ
# ==========================================

print("\n=== ПОДГОТОВКА КОРПУСА ЗАВЕРШЕНА ===")

print("Медицинский корпус готов для следующего этапа RAG.")