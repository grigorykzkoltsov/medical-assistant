from pathlib import Path
import csv
import json


# ==========================================
# 1. НАСТРОЙКИ
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DIR = BASE_DIR / "normalized"
CHUNKS_DIR = BASE_DIR / "chunks"

CSV_PATH = BASE_DIR / "chunks_summary.csv"
JSONL_PATH = BASE_DIR / "chunks.jsonl"

CHUNK_SIZE = 300
OVERLAP = 50
MINIMUM_LENGTH = 20


# ==========================================
# 2. ФУНКЦИЯ ЧАНКИНГА
# ==========================================

def split_with_overlap(
    text,
    chunk_size,
    overlap,
    minimum_length=20
):

    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше 0")

    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")

    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    if minimum_length <= 0 or minimum_length > chunk_size:
        raise ValueError("Некорректная минимальная длина")

    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(text), step):

        raw_chunk = text[start:start + chunk_size]

        chunk = raw_chunk.strip()

        if len(chunk) < minimum_length:
            continue

        chunks.append({
            "text": chunk,
            "start": start,
            "end": start + len(raw_chunk)
        })

    return chunks


# ==========================================
# 3. ПОИСК ДОКУМЕНТОВ
# ==========================================

print("\n=== ПОДГОТОВКА ЧАНКОВ ===")

if not SOURCE_DIR.is_dir():

    print("Ошибка: папка normalized не найдена.")

    raise SystemExit(1)


files = sorted(SOURCE_DIR.glob("*.txt"))

print("Найдено документов:", len(files))

if not files:

    print("Документы не найдены.")

    raise SystemExit(1)


CHUNKS_DIR.mkdir(exist_ok=True)


# ==========================================
# 4. ОБРАБОТКА МЕДИЦИНСКОГО КОРПУСА
# ==========================================

all_chunks = []
documents = []
errors = []
coverage_warnings = []

print("\n=== ОБРАБОТКА ДОКУМЕНТОВ ===")

for document_index, file_path in enumerate(files):

    try:

        text = file_path.read_text(encoding="utf-8")

    except (OSError, UnicodeError) as error:

        errors.append(file_path.name)

        print("Ошибка чтения:", file_path.name, error)

        continue

    documents.append({
        "source": file_path.name,
        "text": text
    })

    chunks = split_with_overlap(
        text,
        CHUNK_SIZE,
        OVERLAP,
        MINIMUM_LENGTH
    )

    # Проверяем покрытие исходного текста
    covered = [False] * len(text)

    for chunk_id, chunk in enumerate(chunks):

        chunk_text = chunk["text"]

        chunk_data = {
            "document_index": document_index,
            "source": file_path.name,
            "chunk_id": chunk_id,
            "length": len(chunk_text),
            "text": chunk_text
        }

        all_chunks.append(chunk_data)

        for position in range(chunk["start"], chunk["end"]):
            covered[position] = True

    missing = sum(
        1 for position, char in enumerate(text)
        if not covered[position] and not char.isspace()
    )

    if missing > 0:

        coverage_warnings.append(file_path.name)

        print(
            "Предупреждение: непокрытых символов:",
            missing
        )

    print(
        file_path.name,
        "| Символов:", len(text),
        "| Чанков:", len(chunks)
    )


if errors or not all_chunks:

    print("Обработка корпуса не завершена успешно.")

    raise SystemExit(1)


# ==========================================
# 5. СОХРАНЕНИЕ ЧАНКОВ
# ==========================================

# Удаляем устаревшие автоматически созданные чанки

expected_names = {
    f"{Path(chunk['source']).stem}_chunk_{chunk['chunk_id']}.txt"
    for chunk in all_chunks
}

for old_file in CHUNKS_DIR.glob("*_chunk_*.txt"):

    if old_file.name not in expected_names:
        old_file.unlink()


# Сохраняем новые чанки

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

print("\nСохранено TXT-файлов:", len(all_chunks))


# ==========================================
# 6. CSV-ОТЧЁТ
# ==========================================

with CSV_PATH.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as csv_file:

    writer = csv.writer(csv_file)

    writer.writerow([
        "document_index",
        "source",
        "chunk_id",
        "length"
    ])

    for chunk in all_chunks:

        writer.writerow([
            chunk["document_index"],
            chunk["source"],
            chunk["chunk_id"],
            chunk["length"]
        ])

print("CSV-отчёт сохранён:", CSV_PATH.name)


# ==========================================
# 7. ЗВЁЗДОЧКА 3. СОХРАНЕНИЕ JSONL
# ==========================================

with JSONL_PATH.open(
    "w",
    encoding="utf-8"
) as jsonl_file:

    for chunk in all_chunks:

        json_line = json.dumps(
            chunk,
            ensure_ascii=False
        )

        jsonl_file.write(json_line + "\n")

print("JSONL-файл сохранён:", JSONL_PATH.name)


# ==========================================
# 8. ОБЩАЯ СТАТИСТИКА
# ==========================================

lengths = [
    chunk["length"]
    for chunk in all_chunks
]

total_length = sum(lengths)

average_length = total_length / len(all_chunks)

print("\n=== ОБЩАЯ СТАТИСТИКА ===")

print("Обработано документов:", len(documents))

print("Всего чанков:", len(all_chunks))

print("Размер чанка:", CHUNK_SIZE)

print("Перекрытие:", OVERLAP)

print("Минимальная длина:", min(lengths))

print("Максимальная длина:", max(lengths))

print("Средняя длина:", round(average_length, 2))

print("Общий объём чанков:", total_length)


# ==========================================
# 9. ЗВЁЗДОЧКА 1. СРАВНЕНИЕ ПАРАМЕТРОВ
# ==========================================

print("\n=== СРАВНЕНИЕ ПАРАМЕТРОВ ===")

parameters = [
    (200, 40),
    (300, 50),
    (400, 80)
]

print("-" * 60)

print(
    f"{'Размер':>12}"
    f"{'Перекрытие':>15}"
    f"{'Чанков':>12}"
)

print("-" * 60)

for size, overlap_value in parameters:

    count = 0

    for document in documents:

        chunks = split_with_overlap(
            document["text"],
            size,
            overlap_value,
            MINIMUM_LENGTH
        )

        count += len(chunks)

    print(
        f"{size:>12}"
        f"{overlap_value:>15}"
        f"{count:>12}"
    )

print("-" * 60)


# ==========================================
# 10. ПРОВЕРКА КАЧЕСТВА
# ==========================================

empty_count = sum(
    1 for chunk in all_chunks
    if not chunk["text"]
)

short_count = sum(
    1 for chunk in all_chunks
    if chunk["length"] < MINIMUM_LENGTH
)

long_count = sum(
    1 for chunk in all_chunks
    if chunk["length"] > CHUNK_SIZE
)

print("\n=== ПРОВЕРКА КАЧЕСТВА ===")

print("Пустых чанков:", empty_count)

print("Слишком коротких:", short_count)

print("Слишком длинных:", long_count)

print("Ошибок чтения:", len(errors))

print(
    "Документов с потерей символов:",
    len(coverage_warnings)
)


# ==========================================
# 11. ПРОВЕРКА JSONL
# ==========================================

with JSONL_PATH.open(
    "r",
    encoding="utf-8"
) as jsonl_file:

    loaded_chunks = [
        json.loads(line)
        for line in jsonl_file
    ]

jsonl_valid = loaded_chunks == all_chunks

print("Проверка JSONL:", jsonl_valid)


# ==========================================
# 12. ЗАВЕРШЕНИЕ
# ==========================================

if (
    empty_count == 0
    and short_count == 0
    and long_count == 0
    and not errors
    and not coverage_warnings
    and jsonl_valid
):

    print("\nТехническая проверка пройдена.")

    print("Чанки подготовлены к созданию эмбеддингов.")

else:

    print("\nНеобходимо проверить результаты обработки.")


print("\n=== ДЕНЬ 18. ОБРАБОТКА ЗАВЕРШЕНА ===")