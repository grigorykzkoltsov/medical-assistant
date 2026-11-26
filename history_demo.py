from gigachat.models import Messages, MessagesRole
from prompts import SYSTEM_PROMPT

max_pairs = 3
messages = [
    Messages(role=MessagesRole.SYSTEM, content=SYSTEM_PROMPT),
]

# Создаём 4 различимые пары (итого 9 элементов: 1 system + 8 обычных)
for i in range(1, 5):
    messages.append(Messages(role=MessagesRole.USER, content=f"Вопрос №{i}: жалоба пациента {i}"))
    messages.append(Messages(role=MessagesRole.ASSISTANT, content=f"Ответ №{i}: рекомендации по случаю {i}"))

print("До сокращения — длина:", len(messages))
for idx, m in enumerate(messages):
    preview = m.content.splitlines()[0][:45]
    print(f"  [{idx}] {m.role}: {preview}...")

# Правило сокращения: оставляем system + последние (2 * max_pairs) обычных сообщений
limit = 1 + 2 * max_pairs
if len(messages) > limit:
    messages = [messages[0]] + messages[-(2 * max_pairs):]

print("\nПосле сокращения — длина:", len(messages))
for idx, m in enumerate(messages):
    preview = m.content.splitlines()[0][:45]
    print(f"  [{idx}] {m.role}: {preview}...")