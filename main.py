import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from prompts import SYSTEM_PROMPT

# 1. Чтение настроек из скрытого файла .env
load_dotenv()
key = os.getenv("GIGACHAT_CREDENTIALS")
scope = os.getenv("GIGACHAT_SCOPE")

# 2. Ввод данных по трём полям и выбор формата ответа
symptoms = input("1. Исходные данные (возраст, жалобы, симптомы пациента): ").strip()
limitations = input("2. Ограничения (аллергии, беременность, хронические болезни — Enter, если нет): ").strip()
goal = input("3. Желаемый результат (на чём сделать акцент — Enter для полного разбора): ").strip()
format_choice = input("4. Выберите формат ответа (1 — краткий, 2 — пошаговый): ").strip()

# 3. Проверка обязательных полей и выбора формата (до обращения к модели)
if not symptoms:
    print("Ошибка: исходные данные пациента обязательны. Запрос не отправлен.")
elif format_choice not in ("1", "2"):
    print("Ошибка: неверный выбор формата. Введите 1 или 2. Запрос не отправлен.")
else:
    if not limitations:
        limitations = "не указано"
    if not goal:
        goal = "полный клинический разбор"

    if format_choice == "1":
        format_instruction = "Краткий ответ: сжато, тезисно, по 2–3 ключевых пункта в каждом из трёх разделов, без развёрнутых пояснений."
    else:
        format_instruction = "Пошаговый ответ: подробный клинический разбор с обоснованием каждого шага диагностики и лечения внутри трёх разделов."

    # 4. Сборка пользовательского промпта по шаблону через f-строку
    user_prompt = f"""Клинический случай для разбора:
- Исходные данные пациента: {symptoms}
- Ограничения и особенности анамнеза: {limitations}
- Желаемый результат консультации: {goal}
- Формат результата: {format_instruction}"""

    print("\n--- Сформированный промпт для отправки ---")
    print(user_prompt)
    print("------------------------------------------\n")

    # 5. Сборка запроса с системной инструкцией и выбранными параметрами генерации
    request = Chat(
        messages=[
            Messages(
                role=MessagesRole.SYSTEM,
                content=SYSTEM_PROMPT,
            ),
            Messages(
                role=MessagesRole.USER,
                content=user_prompt,
            ),
        ],
        temperature=0.2,
        max_tokens=700,
        repetition_penalty=1.05,
    )

    print("Отправляем запрос...")

    with GigaChat(
        credentials=key,
        scope=scope,
        model="GigaChat-2",
        ca_bundle_file="certs/russian_trusted_root_ca.crt",
        timeout=60,
    ) as client:
        response = client.chat(request)

    # 6. Извлечение текста ответа и вывод на экран
    answer = response.choices[0].message.content

    print("Ответ:")
    print(answer)

    # 7. Сохранение последнего успешного промпта и ответа в файлы (Задание 19)
    with open("last_prompt.txt", "w", encoding="utf-8") as f:
        f.write(user_prompt)

    with open("last_answer.txt", "w", encoding="utf-8") as f:
        f.write(answer)

    print("\nЗапрос и ответ сохранены в last_prompt.txt и last_answer.txt.")