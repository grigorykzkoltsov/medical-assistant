import logging
import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from pydantic import BaseModel, Field

# 1. Настройка логирования в day15/app.log (секреты в лог не пишем)
logging.basicConfig(
    filename="day15/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

# 2. Безопасное получение ключа из .env
load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")


# 3. Pydantic-модель из 4 полей с описаниями
class AnalysisResult(BaseModel):
    topic: str = Field(description="Основная тема или предмет запроса")
    category: str = Field(description="Категория (например: программирование, медицина, учёба, поддержка)")
    difficulty: str = Field(description="Уровень сложности: низкая, средняя или высокая")
    summary: str = Field(description="Краткое резюме ответа или сути обращения в 1-2 предложениях")


def get_structured_analysis(client: GigaChat, user_text: str) -> AnalysisResult:
    """Отправляет запрос в GigaChat и строго валидирует ответ по модели AnalysisResult."""
    system_prompt = (
        "Ты — аналитический модуль. Проанализируй запрос пользователя и верни ответ "
        "СТРОГО в виде одного плоского JSON-объекта без markdown-разметки (без ```json) "
        "и без лишнего текста. Используй ровно эти 4 ключа со строковыми значениями:\n"
        '{\n'
        '  "topic": "основная тема запроса",\n'
        '  "category": "категория (программирование, медицина, учёба или поддержка)",\n'
        '  "difficulty": "низкая, средняя или высокая",\n'
        '  "summary": "краткий ответ или резюме сути в 1-2 предложениях"\n'
        '}'
    )
    request = Chat(
        messages=[
            Messages(role=MessagesRole.SYSTEM, content=system_prompt),
            Messages(role=MessagesRole.USER, content=user_text),
        ],
        temperature=0.1,
    )
    response = client.chat(request)
    raw = response.choices[0].message.content.strip()

    # Вырезаем чистый JSON-объект от первой '{' до последней '}'
    start = raw.find("{")
    end = raw.rfind("}")
    if start != -1 and end != -1:
        raw = raw[start : end + 1]

    return AnalysisResult.model_validate_json(raw)


def main():
    logging.info("Запуск итогового анализатора final_day15.py")
    print("=== Надёжный LLM-анализатор (День 15) ===")

    # 4. Получение ввода и очистка пробелов по краям
    text = input("Введите текст или учебный вопрос для анализа: ").strip()

    # 5. Проверка пустого ввода
    if text == "":
        print("Ошибка: сообщение не должно быть пустым.")
        logging.warning("Пустой ввод от пользователя в final_day15.py — запрос отменён")
        return

    # 6. Выполнение запроса и валидация внутри try / except
    try:
        logging.info("Формирование и отправка структурированного запроса к GigaChat API")
        with GigaChat(
            credentials=key,
            scope=scope,
            model="GigaChat-2",
            ca_bundle_file="certs/russian_trusted_root_ca.crt",
            timeout=60,
        ) as client:
            parsed = get_structured_analysis(client, text)

        logging.info("Структурированный ответ успешно получен и провалидирован")

        # 7. Вывод отдельных полей результата
        print("\n--- Результат анализа ---")
        print("Тема:      ", parsed.topic)
        print("Категория: ", parsed.category)
        print("Сложность: ", parsed.difficulty)
        print("Резюме:    ", parsed.summary)

    except Exception as error:
        print("Не удалось выполнить анализ запроса. Попробуйте позже.")
        logging.error("Ошибка при работе final_day15.py: %s", error)


if __name__ == "__main__":
    main()