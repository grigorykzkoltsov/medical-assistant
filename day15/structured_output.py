import json
import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")


def ask_structured(client: GigaChat, prompt: str, schema_model: type[BaseModel]):
    """Получает ответ от GigaChat и валидирует его по строгой Pydantic-схеме."""
    schema_json = json.dumps(schema_model.model_json_schema(), ensure_ascii=False)
    system_msg = (
        "Ты — парсер данных. Верни ответ СТРОГО в формате валидного JSON "
        "без markdown-обёрток (без ```json) и без пояснений, строго по этой JSON-схеме:\n"
        f"{schema_json}"
    )
    request = Chat(
        messages=[
            Messages(role=MessagesRole.SYSTEM, content=system_msg),
            Messages(role=MessagesRole.USER, content=prompt),
        ],
        temperature=0.1,
    )
    response = client.chat(request)
    raw = response.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.strip("`").removeprefix("json").strip()
    return schema_model.model_validate_json(raw)


# === Задания 12–15: Модель Book, создание вручную, ошибка типа и Field ===
print("=== Задания 12–15: Проверка Pydantic-модели Book ===")


class Book(BaseModel):
    title: str = Field(description="Название книги")
    author: str = Field(description="Автор книги")
    year: int = Field(description="Год издания (целое число)")


# Задание 13: создаём объект вручную и выводим поля
book = Book(title="Мастер и Маргарита", author="Михаил Булгаков", year=1967)
print("Книга:", book.title, "| Автор:", book.author, "| Год:", book.year)

# Задание 14: проверяем ошибку типа при передаче текста в числовое поле year
try:
    bad_book = Book(title="Тест", author="Автор", year="не число")
except ValidationError as error:
    print("Pydantic поймал ошибку типа в поле year:\n", error.errors()[0]["msg"])


# === Задания 16–19: Структурированный вывод от GigaChat ===
class StudentInfo(BaseModel):
    name: str = Field(description="Имя студента")
    group: str = Field(description="Учебная группа")
    score: int = Field(description="Количество баллов (целое число)")


class MessageClassification(BaseModel):
    category: str = Field(description="Категория обращения (например: техническая поддержка, учёба, оплата)")
    confidence: int = Field(description="Уверенность классификации от 1 до 100")


class TopicAnalysis(BaseModel):
    topic: str = Field(description="Основная тема вопроса")
    difficulty: str = Field(description="Сложность: низкая, средняя или высокая")
    summary: str = Field(description="Краткое резюме ответа в 1-2 предложениях")


with GigaChat(
    credentials=key,
    scope=scope,
    model="GigaChat-2",
    ca_bundle_file="certs/russian_trusted_root_ca.crt",
    timeout=60,
) as client:
    # Задание 16: извлечение данных студента
    print("\n=== Задание 16: Извлечение данных студента ===")
    student = ask_structured(
        client,
        "Извлеки данные из текста: Анна из группы 1ИИ-1 получила 87 баллов.",
        StudentInfo,
    )
    print(f"Имя: {student.name} | Группа: {student.group} | Баллы: {student.score}")

    # Задание 17: классификация сообщения
    print("\n=== Задание 17: Классификация сообщения ===")
    classification = ask_structured(
        client,
        "Классифицируй сообщение пользователя: 'Не могу зайти в личный кабинет, пишет ошибку 401.'",
        MessageClassification,
    )
    print(f"Категория: {classification.category} | Уверенность: {classification.confidence}%")

    # Задания 18 и 19: анализ темы по строгой схеме
    print("\n=== Задания 18–19: Анализ темы ===")
    analysis = ask_structured(
        client,
        "Проанализируй учебный вопрос: 'Как работает обработка исключений try/except в Python?'",
        TopicAnalysis,
    )
    print("Тема:", analysis.topic)
    print("Сложность:", analysis.difficulty)
    print("Резюме:", analysis.summary)