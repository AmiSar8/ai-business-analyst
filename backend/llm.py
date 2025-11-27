import time
import json
import re
import google.generativeai as genai
from env_config import GEMINI_API_KEY, MODEL_NAME

# ---------------------------------------------------------
# INIT MODEL
# ---------------------------------------------------------
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(MODEL_NAME)


# ---------------------------------------------------------
# SAFE LLM CALL
# ---------------------------------------------------------
def llm(prompt: str, max_retries: int = 3):
    for attempt in range(max_retries):
        try:
            response = model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.2,
                    "top_p": 0.8,
                    "max_output_tokens": 2048,
                }
            )

            if not hasattr(response, "text") or not response.text:
                raise ValueError("Empty response")

            return response.text.strip()

        except Exception as e:
            print(f"[LLM ERROR] {e} (attempt {attempt+1})")
            time.sleep(1.2 * (attempt + 1))

    return None


# ---------------------------------------------------------
# JSON EXTRACTOR
# ---------------------------------------------------------
def extract_json(text: str):
    """
    Вырезает JSON из ответа модели, даже если там мусор или текст до/после.
    """
    json_match = re.search(r"\{[\s\S]*\}", text)
    if not json_match:
        return None

    json_text = json_match.group(0)

    try:
        return json.loads(json_text)
    except:
        # Попытка восстановить JSON
        try:
            json_text = json_text.replace("\n", " ")
            json_text = json_text.replace(",]", "]")
            json_text = json_text.replace(",}", "}")
            return json.loads(json_text)
        except Exception as e:
            print("[JSON ERROR] Не удалось восстановить JSON:", e)
            return None


# ---------------------------------------------------------
# GENERATE BRD FROM TENDER DATA
# ---------------------------------------------------------
def generate_brd_from_tender(tender: dict):
    """
    Генерирует профессиональный BRD-документ на основе данных тендера.
    Возвращает уже готовый JSON (dict), а не текст.
    """

    prompt = f"""
Ты — Senior AI Business Analyst ForteBank.

Создай профессиональный BRD-документ по данным тендера.
Строго соблюдай структуру и пиши ТОЛЬКО JSON.
Никакого текста до, после или вокруг.

Данные тендера:
{json.dumps(tender, ensure_ascii=False, indent=2)}

Структура:
{{
  "goal": "цель проекта",
  "problem": "постановка проблемы",
  "actors": ["..."],
  "user_stories": ["..."],
  "acceptance_criteria": ["..."],
  "business_rules": ["..."],
  "kpi": ["..."],
  "risks": ["..."],
  "success_criteria": ["..."],
  "scope_in": ["..."],
  "scope_out": ["..."],
  "assumptions": ["..."]
}}

ПИШИ ТОЛЬКО КОРРЕКТНЫЙ JSON.
"""

    raw = llm(prompt)

    if not raw:
        return {"error": "LLM не ответила"}

    # Вырезаем JSON из ответа
    brd = extract_json(raw)

    if not brd:
        return {"error": "LLM вернул некорректный JSON", "raw": raw}

    return brd
