import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from prompts import SYSTEM_PROMPT

# 1. Загрузка настроек из .env
load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

# 2. Создаём историю до цикла с одним системным сообщением, задаём лимит и счётчик обменов
max_pairs = 3
messages = [
    Messages(role=MessagesRole.SYSTEM, content=SYSTEM_PROMPT),
]
exchange_count = 0
history_file = "chat_history.txt"

# Задание 19: отметка нового запуска в журнале (режим "a" дописывает в конец файла)
with open(history_file, "a", encoding="utf-8") as f:
    f.write("\n=== Новый запуск ===\n")

print("=== Клинический ассистент врача (диалог с историей) ===")
print("Доступные команды:")
print("  история  — показать количество сообщений и их роли")
print("  очистить — сбросить историю текущего разговора")
print("  выход    — завершить работу программы")

# 3. Цикл общения внутри with GigaChat
with GigaChat(
    credentials=key,
    scope=scope,
    model="GigaChat-2",
    ca_bundle_file="certs/russian_trusted_root_ca.crt",
    timeout=60,
) as client:
    while True:
        user_text = input("\nВы: ").strip()
        command = user_text.lower()

        if command == "выход":
            print(f"Диалог завершён. Успешных обменов за запуск: {exchange_count}.")
            break

        if command == "очистить":
            messages = [messages[0]]
            with open(history_file, "a", encoding="utf-8") as f:
                f.write("История текущего диалога очищена\n\n")
            print("История очищена. Осталась системная инструкция (длина: 1).")
            continue

        if command == "история":
            roles = [m.role for m in messages]
            print(f"Количество сообщений: {len(messages)} | Роли: {roles}")
            continue

        if not user_text:
            print("Пустое сообщение. Введите вопрос или команду.")
            continue

        messages.append(Messages(role=MessagesRole.USER, content=user_text))

        request = Chat(
            messages=messages,
            temperature=0.2,
            max_tokens=700,
            repetition_penalty=1.05,
        )

        print("Помощник думает...")
        response = client.chat(request)
        answer = response.choices[0].message.content

        print(f"\nПомощник:\n{answer}")
        messages.append(Messages(role=MessagesRole.ASSISTANT, content=answer))

        # Увеличиваем счётчик успешных обменов
        exchange_count += 1

        # Задание 18: записываем завершённый обмен в chat_history.txt
        with open(history_file, "a", encoding="utf-8") as f:
            f.write(f"Пользователь: {user_text}\n")
            f.write(f"Помощник: {answer}\n\n")

        # Задание 17: сокращаем память при превышении лимита (1 system + 3 последние пары = 7)
        limit = 1 + 2 * max_pairs
        if len(messages) > limit:
            messages = [messages[0]] + messages[-(2 * max_pairs):]

        print(f"\n[В памяти сохранено сообщений: {len(messages)}]")