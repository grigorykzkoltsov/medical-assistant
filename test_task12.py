import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages, MessagesRole

load_dotenv()

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model="GigaChat-2",
    ca_bundle_file="certs/russian_trusted_root_ca.crt",
    timeout=60,
) as client:
    # Опыт 12.1: Классификация
    prompt_classify = """Классифицируй обращение пациента строго по одной из трёх категорий:
- экстренная помощь
- плановый приём
- профилактический осмотр

Правило: напиши в ответе ТОЛЬКО название одной подходящей категории без пояснений.
Описание пациента: «Третий день лёгкий насморк, температура 36.8, хочу закрыть больничный лист или продлить его у терапевта»."""

    res1 = client.chat(Chat(messages=[Messages(role=MessagesRole.USER, content=prompt_classify)]))
    print("=== Классификация ===")
    print(res1.choices[0].message.content)

    # Опыт 12.2: Извлечение данных (включая текст, где одного поля нет)
    prompt_extract = """Извлеки из текста сведения строго по трём полям:
- Симптомы:
- Возраст:
- Ограничения:

Правило: если каких-то сведений в тексте нет, обязательно напиши «не указано», ничего не выдумывай.
Текст: «У пациента сильная головная боль со вчерашнего вечера и светобоязнь, есть аллергия на ибупрофен»."""

    res2 = client.chat(Chat(messages=[Messages(role=MessagesRole.USER, content=prompt_extract)]))
    print("\n=== Извлечение данных ===")
    print(res2.choices[0].message.content)