import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole
from prompts import SYSTEM_PROMPT

load_dotenv()

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model="GigaChat-2",
    ca_bundle_file="certs/russian_trusted_root_ca.crt",
    timeout=60,
) as client:
    # --- ЗАДАНИЕ 14: Сравнение temperature=0.2 и temperature=1.0 (по 3 запуска) ---
    creative_prompt = (
        "Придумай 3 оригинальных названия для научно-популярной лекции врача "
        "о профилактике гипертонии и стресса у офисных сотрудников."
    )
    print("=== ЗАДАНИЕ 14: TEMPERATURE 0.2 vs 1.0 ===")
    for temp in (0.2, 1.0):
        print(f"\n--- Режим temperature = {temp} ---")
        for i in range(1, 4):
            req = Chat(
                messages=[Messages(role=MessagesRole.USER, content=creative_prompt)],
                temperature=temp,
                max_tokens=200,
            )
            res = client.chat(req)
            print(f"Запуск {i}:\n{res.choices[0].message.content}\n")

    # --- ЗАДАНИЕ 16: Проверка ограничения длины max_tokens (80 vs 400) ---
    long_prompt = (
        "Клинический случай: мужчина 48 лет, давящая боль за грудиной 20 минут, "
        "холодный пот, одышка. Дай пошаговый клинический разбор."
    )
    print("=== ЗАДАНИЕ 16: MAX_TOKENS 80 vs 400 ===")
    for tokens in (80, 400):
        req = Chat(
            messages=[
                Messages(role=MessagesRole.SYSTEM, content=SYSTEM_PROMPT),
                Messages(role=MessagesRole.USER, content=long_prompt),
            ],
            temperature=0.2,
            max_tokens=tokens,
        )
        res = client.chat(req)
        print(f"\n--- Лимит max_tokens = {tokens} ---")
        print(res.choices[0].message.content)

    # --- ЗАДАНИЕ 17: Проверка повторений repetition_penalty (1.0 vs 1.05) ---
    repeat_prompt = (
        "Перечисли 6 рекомендаций пациенту с артериальной гипертензией по изменению образа жизни."
    )
    print("\n=== ЗАДАНИЕ 17: REPETITION_PENALTY 1.0 vs 1.05 ===")
    for penalty in (1.0, 1.05):
        req = Chat(
            messages=[Messages(role=MessagesRole.USER, content=repeat_prompt)],
            temperature=0.3,
            max_tokens=250,
            repetition_penalty=penalty,
        )
        res = client.chat(req)
        print(f"\n--- repetition_penalty = {penalty} ---")
        print(res.choices[0].message.content)