# ==========================================
# Задание 1. Разбиение по 10 символов
# ==========================================

print("=== Задание 1. Простое разбиение ===")

text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234"
chunk_size = 10

chunks = []

for start in range(0, len(text), chunk_size):
    chunk = text[start:start + chunk_size]
    chunks.append(chunk)

print("Исходный текст:", text)
print("Длина текста:", len(text))
print("Чанки:", chunks)
print("Количество чанков:", len(chunks))


# ==========================================
# Задание 2. Изменяем размер чанка
# ==========================================

print("\n=== Задание 2. Размер чанка 7 ===")

chunk_size = 7
chunks = []

for start in range(0, len(text), chunk_size):
    chunk = text[start:start + chunk_size]
    chunks.append(chunk)

print("Чанки:", chunks)
print("Количество чанков:", len(chunks))


# ==========================================
# Задание 3. Последний чанк
# ==========================================

print("\n=== Задание 3. Последний чанк ===")

print("Последний чанк:", chunks[-1])
print("Длина последнего чанка:", len(chunks[-1]))


# ==========================================
# Задание 4. Функция чанкинга
# ==========================================

def split_into_chunks(text, chunk_size):

    if chunk_size <= 0:
        raise ValueError("Размер чанка должен быть больше 0")

    chunks = []

    for start in range(0, len(text), chunk_size):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)

    return chunks


print("\n=== Задание 4. Проверка функции ===")

medical_text = (
    "Острый бронхит. Основной симптом — кашель. "
    "Необходимо учитывать противопоказания."
)

chunks = split_into_chunks(medical_text, 30)

for chunk_id, chunk in enumerate(chunks):

    print("Чанк:", chunk_id)
    print("Текст:", chunk)
    print("Длина:", len(chunk))
    print("---")

print("Всего чанков:", len(chunks))

# ==========================================
# Задание 5. Вычисляем шаг
# ==========================================

print("\n=== Задание 5. Шаг чанкинга ===")

chunk_size = 100
overlap = 20

step = chunk_size - overlap

print("Размер чанка:", chunk_size)
print("Перекрытие:", overlap)
print("Шаг:", step)


# ==========================================
# Задание 6. Чанкинг с перекрытием
# ==========================================

def split_with_overlap(text, chunk_size, overlap):

    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше 0")

    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")

    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)

    return chunks


print("\n=== Задание 6. Перекрытие ===")

test_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234"

chunks = split_with_overlap(test_text, 20, 5)

for chunk in chunks:
    print(chunk)


# ==========================================
# Задание 7. Сравнение
# ==========================================

print("\n=== Задание 7. Сравнение ===")

print("Без перекрытия:")
print(split_into_chunks(test_text, 20))

print("С перекрытием:")
print(split_with_overlap(test_text, 20, 5))


# ==========================================
# Задание 8. Проверка ошибочных параметров
# ==========================================

print("\n=== Задание 8. Ошибочные параметры ===")

test_parameters = [
    (20, 20),
    (20, 25),
    (20, -5),
    (0, 0)
]

for size, overlap_value in test_parameters:

    try:
        split_with_overlap(test_text, size, overlap_value)

    except ValueError as error:
        print(
            "Размер:", size,
            "Overlap:", overlap_value,
            "Ошибка:", error
        )


# ==========================================
# Задание 9. Удаление лишних пробелов
# ==========================================

print("\n=== Задание 9. strip() ===")

dirty_chunk = "    Бронхиальная астма    "

print("До:", repr(dirty_chunk))
print("После:", repr(dirty_chunk.strip()))


# ==========================================
# Задание 10. Удаление пустых чанков
# ==========================================

print("\n=== Задание 10. Пустые чанки ===")

test_chunks = [
    "Острый бронхит",
    "     ",
    "",
    "Бронхиальная астма"
]

clean_chunks = []

for chunk in test_chunks:

    chunk = chunk.strip()

    if chunk:
        clean_chunks.append(chunk)

print("До:", test_chunks)
print("После:", clean_chunks)


# ==========================================
# Задание 11. Минимальная длина чанка
# ==========================================

print("\n=== Задание 11. Минимальная длина ===")

minimum_length = 20

test_chunks = [
    "Кашель",
    "Необходимо учитывать противопоказания.",
    "МРТ",
    "Проверка аллергологического анамнеза."
]

filtered_chunks = []

for chunk in test_chunks:

    if len(chunk) >= minimum_length:
        filtered_chunks.append(chunk)

print("До фильтрации:", test_chunks)
print("После фильтрации:", filtered_chunks)


# ==========================================
# Улучшенная функция чанкинга
# ==========================================

def create_chunks(
    text,
    chunk_size,
    overlap,
    minimum_length=20
):

    chunks = split_with_overlap(
        text,
        chunk_size,
        overlap
    )

    result = []

    for chunk in chunks:

        chunk = chunk.strip()

        if not chunk:
            continue

        if len(chunk) < minimum_length:
            continue

        result.append(chunk)

    return result


# ==========================================
# Задания 12–14. Метаданные
# ==========================================

print("\n=== Задания 12–14. Метаданные ===")

example_chunks = [
    "Основной симптом — кашель.",
    "Необходимо учитывать противопоказания."
]

chunk_documents = []

for chunk_id, chunk in enumerate(example_chunks):

    chunk_data = {
        "source": "acute_bronchitis.txt",
        "chunk_id": chunk_id,
        "length": len(chunk),
        "text": chunk
    }

    chunk_documents.append(chunk_data)

for document in chunk_documents:
    print(document)


# ==========================================
# Задание 15. Читаем медицинский документ
# ==========================================

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SOURCE_DIR = BASE_DIR / "normalized"

print("\n=== Задание 15. Чтение документа ===")

file_path = SOURCE_DIR / "acute_bronchitis.txt"

text = file_path.read_text(encoding="utf-8")

print("Источник:", file_path.name)
print("Размер документа:", len(text))


# ==========================================
# Задание 16. Разбиваем медицинский документ
# ==========================================

print("\n=== Задание 16. Чанкинг документа ===")

CHUNK_SIZE = 200
OVERLAP = 40
MINIMUM_LENGTH = 20

chunks = create_chunks(
    text,
    CHUNK_SIZE,
    OVERLAP,
    MINIMUM_LENGTH
)

print("Размер чанка:", CHUNK_SIZE)
print("Перекрытие:", OVERLAP)
print("Количество чанков:", len(chunks))


# ==========================================
# Задание 17. Номера и размеры чанков
# ==========================================

print("\n=== Задание 17. Размеры чанков ===")

for chunk_id, chunk in enumerate(chunks):

    print(
        "Чанк:", chunk_id,
        "| Символов:", len(chunk)
    )


# ==========================================
# Задание 18. Визуальная проверка
# ==========================================

print("\n=== Задание 18. Первые три чанка ===")

for chunk_id, chunk in enumerate(chunks[:3]):

    print("\nЧанк:", chunk_id)
    print("Источник:", file_path.name)
    print("Длина:", len(chunk))
    print("Текст:")
    print(chunk)
    print("-" * 60)

    # ==========================================
# Задания 19–20. Чанкинг всего корпуса
# ==========================================

import csv

print("\n=== ЧАНКИНГ МЕДИЦИНСКОГО КОРПУСА ===")

files = sorted(SOURCE_DIR.glob("*.txt"))

all_chunks = []

CHUNK_SIZE = 300
OVERLAP = 50
MINIMUM_LENGTH = 20

for file_path in files:

    text = file_path.read_text(encoding="utf-8")

    chunks = create_chunks(
        text,
        CHUNK_SIZE,
        OVERLAP,
        MINIMUM_LENGTH
    )

    for chunk_id, chunk in enumerate(chunks):

        chunk_data = {
            "source": file_path.name,
            "chunk_id": chunk_id,
            "length": len(chunk),
            "text": chunk
        }

        all_chunks.append(chunk_data)

    print(
        file_path.name,
        "— чанков:", len(chunks)
    )


# ==========================================
# Задание 21. Количество документов и чанков
# ==========================================

print("\n=== Задание 21. Количество ===")

print("Количество документов:", len(files))
print("Всего чанков:", len(all_chunks))


# ==========================================
# Задание 22. Средняя длина чанка
# ==========================================

print("\n=== Задание 22. Средняя длина ===")

total_length = 0

for chunk in all_chunks:

    total_length += chunk["length"]

if all_chunks:

    average_length = total_length / len(all_chunks)

    print("Общая длина чанков:", total_length)
    print("Средняя длина:", round(average_length, 2))

else:

    print("Чанки не найдены.")


# ==========================================
# Задание 23. Создаём папку chunks
# ==========================================

CHUNKS_DIR = BASE_DIR / "chunks"

CHUNKS_DIR.mkdir(exist_ok=True)

print("\nПапка chunks создана.")


# ==========================================
# Задание 24. Сохраняем чанки
# ==========================================

for chunk in all_chunks:

    source_stem = Path(chunk["source"]).stem

    filename = (
        f"{source_stem}_chunk_{chunk['chunk_id']}.txt"
    )

    output_path = CHUNKS_DIR / filename

    output_path.write_text(
        chunk["text"],
        encoding="utf-8"
    )

print("Чанки сохранены:", len(all_chunks))


# ==========================================
# Задание 25. CSV-сводка
# ==========================================

CSV_PATH = BASE_DIR / "chunks_summary.csv"

with CSV_PATH.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as csv_file:

    writer = csv.writer(csv_file)

    writer.writerow([
        "source",
        "chunk_id",
        "length"
    ])

    for chunk in all_chunks:

        writer.writerow([
            chunk["source"],
            chunk["chunk_id"],
            chunk["length"]
        ])

print("CSV-отчёт сохранён:", CSV_PATH.name)


# ==========================================
# Задания 26–29. Исправление ошибок
# ==========================================

print("\n=== Задания 26–29. Исправление ошибок ===")

print("26. Правильный шаг range(): chunk_size или step")
print("27. Правильная формула: step = chunk_size - overlap")
print("28. Правильная распаковка: for chunk_id, chunk in enumerate(chunks)")
print("29. Для имени файла используется f-строка")


# ==========================================
# Уровень 9. Предсказание результата
# ==========================================

print("\n=== Предсказание результата ===")

test_text = "ABCDEFGHIJ"

print("Пример 1:", test_text[0:4])

print("Пример 2:", 10 - 3)

print("Пример 3:")

for i, x in enumerate(["A", "B", "C"]):
    print(i, x)


# ==========================================
# Задание 30. Сравнение размеров чанков
# ==========================================

print("\n=== Задание 30. Сравнение параметров ===")

file_path = SOURCE_DIR / "acute_bronchitis.txt"

text = file_path.read_text(encoding="utf-8")

parameters = [
    (200, 40),
    (400, 80)
]

for size, overlap_value in parameters:

    chunks = create_chunks(
        text,
        size,
        overlap_value,
        MINIMUM_LENGTH
    )

    print(
        "Размер:", size,
        "| Overlap:", overlap_value,
        "| Чанков:", len(chunks)
    )


# ==========================================
# Задание 31. Итоговая сводка корпуса
# ==========================================

print("\n=== Задание 31. Сводка корпуса ===")

print("-" * 60)

print(
    f"{'Документ':35}"
    f"{'Чанков':>10}"
)

print("-" * 60)

for file_path in files:

    count = 0

    for chunk in all_chunks:

        if chunk["source"] == file_path.name:
            count += 1

    print(f"{file_path.name:35}{count:>10}")

print("-" * 60)

print("Всего документов:", len(files))
print("Всего чанков:", len(all_chunks))


# ==========================================
# Проверка качества
# ==========================================

print("\n=== ПРОВЕРКА КАЧЕСТВА ===")

empty_count = 0
short_count = 0
long_count = 0

for chunk in all_chunks:

    if not chunk["text"]:
        empty_count += 1

    if chunk["length"] < MINIMUM_LENGTH:
        short_count += 1

    if chunk["length"] > CHUNK_SIZE:
        long_count += 1

print("Пустых чанков:", empty_count)
print("Слишком коротких чанков:", short_count)
print("Слишком длинных чанков:", long_count)

print("\n=== ОБРАБОТКА КОРПУСА ЗАВЕРШЕНА ===")