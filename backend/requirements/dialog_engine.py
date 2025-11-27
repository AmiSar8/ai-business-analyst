from typing import Dict
from pydantic import BaseModel
from llm import llm

# ✔ 7 обязательных вопросов BASIC
BASIC_FIELDS = {
    "goal": "Цель проекта",
    "pain_points": "Какие проблемы вы хотите решить",
    "actors": "Кто основные пользователи (актеры)",
    "kpi": "Какие ожидаемые KPI",
    "constraints": "Какие ограничения нужно учитывать",
    "risks": "Какие риски существуют",
    "success_criteria": "Как выглядит успешный финальный результат"
}

# ✔ Полный набор полей для документа / PDF
FULL_FIELDS = {
    "goal": "",
    "pain_points": "",
    "actors": "",
    "user_stories": "",
    "acceptance_criteria": "",
    "business_rules": "",
    "kpi": "",
    "constraints": "",
    "risks": "",
    "success_criteria": "",
    "leading_indicators": "",
    "scope_in": "",
    "scope_out": "",
    "assumptions": ""
}

STOP_WORDS = ["стоп", "хватит", "готово", "finish", "done", "stop", "__finish__"]


class DialogState(BaseModel):
    mode: str = "basic"
    answers: Dict[str, str] = {}
    current_field: str | None = None
    finished: bool = False
    deep_history: list = []


class ProDialogEngine:
    def __init__(self):
        self.sessions: Dict[str, DialogState] = {}

    # ----------------------
    # START SESSION
    # ----------------------
    def start_session(self, session_id: str, mode="basic"):
        self.sessions[session_id] = DialogState(mode=mode)

        if mode == "basic":
            return "Здравствуйте! Включён BASIC режим (7 ключевых вопросов). Опишите ваш проект."
        else:
            return "Здравствуйте! Включён DEEP режим. Я буду задавать follow-up вопросы, пока вы не скажете 'стоп'. Начните с описания проекта."

    # ----------------------
    # PROCESS MESSAGE
    # ----------------------
    def process_message(self, session_id: str, user_message: str):
        msg = user_message.strip()
        msg_l = msg.lower()
        state = self.sessions[session_id]

        # STOP
        if msg_l in STOP_WORDS:
            state.finished = True
            return {"finished": True, "message": "Спасибо! Диалог завершён. Готов сформировать документ."}

        # ----------------------
        # DEEP MODE
        # ----------------------
        if state.mode == "deep":
            state.deep_history.append(msg)

            prompt = f"""
Ты — эксперт бизнес-аналитик.
Пользователь сказал: "{msg}"

Задай ОДИН короткий follow-up вопрос.
"""
            follow_up = llm(prompt)
            return {"finished": False, "message": follow_up}

        # ----------------------
        # BASIC MODE (7 вопросов)
        # ----------------------
        if state.current_field:
            state.answers[state.current_field] = msg
            state.current_field = None

        if len(state.answers) >= 7:
            state.finished = True
            return {
                "finished": True,
                "message": "Спасибо! Все 7 ключевых вопросов заполнены. Можно формировать документ."
            }

        missing = [key for key in BASIC_FIELDS if key not in state.answers]

        if not missing:
            state.finished = True
            return {"finished": True, "message": "Спасибо! Данные собраны."}

        next_field = missing[0]
        state.current_field = next_field

        prompt = f"""
Ты — бизнес-аналитик.
Требуется информация: "{BASIC_FIELDS[next_field]}".
Сформулируй один короткий follow-up вопрос.
"""
        follow_up = llm(prompt)

        return {"finished": False, "message": follow_up}

    # ----------------------
    # FINAL DATA
    # ----------------------
    def get_final_data(self, session_id: str):
        state = self.sessions[session_id]

        completed = FULL_FIELDS.copy()
        completed.update(state.answers)

        return completed
