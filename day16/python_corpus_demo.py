from pathlib import Path


# Указываем пути к папкам
base_dir = Path(__file__).resolve().parent
corpus_dir = base_dir / "python_corpus"
cleaned_dir = base_dir / "python_cleaned"


# Функция очистки текста
def clean_text(text):
    clean_lines = []

    for line in text.splitlines():
        line = line.strip()

        if line != "":
            clean_lines.append(line)

    return "\n".join(clean_lines)


# Поиск документов
files = sorted(corpus_dir.glob("*.txt"))

# Создание папки для очищенных файлов
cleaned_dir.mkdir(exist_ok=True)

documents = []


# Чтение и очистка документов
for file_path in files:

    text = file_path.read_text(encoding="utf-8")
    text = clean_text(text)

    if text == "":
        continue

    document = {
        "source": file_path.name,
        "text": text
    }

    documents.append(document)

    output_path = cleaned_dir / file_path.name
    output_path.write_text(text, encoding="utf-8")


# Формирование сводки
print("=== КОРПУС ДОКУМЕНТОВ ПО PYTHON ===")
print("Количество документов:", len(documents))

total_chars = 0

print("-" * 50)
print(f"{'Документ':30} {'Символов':>10}")
print("-" * 50)

for document in documents:

    chars = len(document["text"])
    total_chars += chars

    print(f"{document['source']:30} {chars:>10}")

print("-" * 50)
print("Общий объём корпуса:", total_chars)
print("Обработка завершена.")