# backend/requirements/diagrams.py

def generate_flow_diagram(requirements, llm):
    prompt = f"""
На основе требований создай mermaid flowchart диаграмму.
Только код mermaid, без пояснений.

Пример:
flowchart TD
    User --> System
    System --> DB
"""
    return llm(prompt)
