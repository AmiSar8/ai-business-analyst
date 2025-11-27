from llm import llm
import json

REQUIREMENTS_PROMPT = """
Ты — опытный бизнес-аналитик ForteBank.

На основе данных пользователя сгенерируй полный набор бизнес-требований.

Верни строго JSON:

{
  "goal": "",
  "problem_statement": "",
  "actors": [],
  "user_stories": [],
  "acceptance_criteria": [],
  "business_rules": [],
  "kpi": [],
  "constraints": [],
  "risks": [],
  "success_criteria": "",
  "leading_indicators": [],
  "scope_in": [],
  "scope_out": [],
  "assumptions": []
}

Правила:
- Leading Indicators — ранние индикаторы успеха (5–7 штук)
- User Stories: "Как <роль>, я хочу <действие>, чтобы <ценность>"
- Acceptance Criteria — измеримые критерии
- Business Rules — обязательные правила
- Только JSON
"""

def build_requirements(requirements_data: dict):

    prompt = REQUIREMENTS_PROMPT + "\n\nДанные пользователя:\n" + json.dumps(
        requirements_data, ensure_ascii=False, indent=2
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
                return {"error": "JSON parse error", "raw": response}

    return {"error": "Unknown output", "raw": response}
