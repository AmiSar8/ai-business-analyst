# backend/requirements/diagram_generator.py

from llm import llm
import json

BASE_PROMPT = """
Ты — Senior System Analyst в ForteBank.
Тебе нужно построить профессиональную диаграмму на языке Mermaid.

Требования:
- Всегда возвращай строго JSON формата:
{
  "diagram_type": "",
  "mermaid_code": ""
}
- Никаких комментариев, markdown, пояснений.
- Код должен быть валидным Mermaid.
- Русский язык допустим.
"""

USECASE_PROMPT = """
Сгенерируй профессиональную Use Case диаграмму.

Правила:
- Формат: usecaseDiagram
- Актёры: Клиент, Администратор, Аналитик.
- 5–7 ключевых сценариев (user stories).
- Без посторонних символов.
"""

FLOWCHART_PROMPT = """
Сгенерируй технологический Flowchart процесса отправки умных уведомлений.

Правила:
- Логика: Событие → Анализ → Персонализация → Отправка → Получение → Обратная связь.
- Используй graph TD.
- 8–12 узлов.
"""

ACTIVITY_PROMPT = """
Сгенерируй Activity Diagram на Mermaid.

Правила:
- Используй stateDiagram-v2.
- Логика: Start → Анализ → Персонализация → Отправка → Получение → Feedback → End.
"""

def generate_diagram(requirements_data: dict, diagram_type: str = "flowchart"):

    prompt_map = {
        "flowchart": FLOWCHART_PROMPT,
        "activity": ACTIVITY_PROMPT,
        "usecase": USECASE_PROMPT
    }

    selected_prompt = prompt_map.get(diagram_type, FLOWCHART_PROMPT)

    prompt = (
        BASE_PROMPT
        + "\n"
        + selected_prompt
        + "\n\nКонтекст требований:\n"
        + json.dumps(requirements_data, ensure_ascii=False, indent=2)
    )

    response = llm(prompt)

    try:
        return json.loads(response)
    except:
        start = response.find("{")
        end = response.rfind("}")
        if start != -1 and end != -1:
            try:
                return json.loads(response[start:end+1])
            except:
                pass

    return {
        "diagram_type": diagram_type,
        "mermaid_code": "graph TD; A[Ошибка генерации диаграммы];"
    }
