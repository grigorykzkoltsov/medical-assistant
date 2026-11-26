import logging
import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole

load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

# Задание 5: настройка логирования в файл day15/app.log
logging.basicConfig(
    filename="day15/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

# Задания 5 и 6: запись уровней INFO, WARNING и ERROR
logging.info("Программа запущена")
logging.warning("Тестовое предупреждение уровня WARNING")
logging.error("Тестовая запись уровня ERROR")

# Задания 10 и 11: проверка пустого ввода через strip() и запись WARNING
user_prompt = input("Введите запрос для модели (попробуйте нажать Enter или ввести пробелы): ").strip()

if user_prompt == "":
    print("Ошибка: ввод не должен быть пустым.")
    logging.warning("Получен пустой ввод от пользователя — запрос к API отменён")
else:
    # Задания 7, 8 и 9: логирование этапов API и технической ошибки без вывода ключа
    try:
        logging.info("Начало запроса к GigaChat API")
        with GigaChat(
            credentials=key,
            scope=scope,
            model="GigaChat-2",
            ca_bundle_file="certs/russian_trusted_root_ca.crt",
            timeout=60,
        ) as client:
            request = Chat(
                messages=[Messages(role=MessagesRole.USER, content=user_prompt)]
            )
            response = client.chat(request)
            answer = response.choices[0].message.content

        print("Ответ модели:", answer)
        logging.info("Ответ от GigaChat API успешно получен")
    except Exception as error:
        print("Не удалось получить ответ от API")
        logging.error("Ошибка при обращении к API: %s", error)