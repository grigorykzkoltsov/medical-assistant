import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole

load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

# === Задания 1 и 2: Простая ошибка преобразования числа + сохранение объекта ошибки ===
print("--- Проверка 1: Ввод числа ---")
user_number = input("Введите целое число (попробуйте ввести буквы для проверки ошибки): ")
try:
    number = int(user_number)
    print("Вы ввели число:", number)
except Exception as error:
    print("Ошибка: нужно ввести именно целое число!")
    print("Техническая деталь для разработчика:", error)

# === Задания 3 и 4: Запрос к API внутри try / except с понятным сообщением ===
print("\n--- Проверка 2: Безопасный запрос к GigaChat API ---")
try:
    with GigaChat(
        credentials=key,
        scope=scope,
        model="GigaChat-2",
        ca_bundle_file="certs/russian_trusted_root_ca.crt",
        timeout=60,
    ) as client:
        request = Chat(
            messages=[
                Messages(
                    role=MessagesRole.USER,
                    content="Объясни, что такое API, в 2 коротких предложениях.",
                )
            ]
        )
        response = client.chat(request)
        print("Ответ модели:", response.choices[0].message.content)
except Exception as error:
    # Пользователю показываем только короткую понятную фразу (Задание 4)
    print("Не удалось получить ответ")