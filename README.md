AI Business Analyst

Automated system for collecting business requirements and generating project documentation
Hackathon: AI Hackathon ForteBank — Case #4

1. Project Description

AI Business Analyst is an intelligent system that automates the work of a business analyst:

conducts a structured dialogue with the customer

collects and organizes business requirements

generates a full BRD document

builds process diagrams

exports the final result to PDF or sends it to Confluence (mock mode)

The system reduces BA workload by 70–80%, eliminating manual creation of documentation.

The product supports two modes:

Mode	Description
BASIC	Asks exactly 7 key questions (goal, problem, actors, KPI, risks, etc.)
DEEP	Generates contextual follow-up questions until full understanding
2. Key Functionality
2.1 Requirements Collection Dialogue

Context-aware conversational interface

Two modes: BASIC and DEEP

Session tracking and state management

Automatic normalization and structuring of user responses

2.2 BRD (Business Requirements Document) Generation

The system produces a complete structured BRD, including:

Goal

Problem Statement

Actors

User Stories

Acceptance Criteria

Business Rules

KPI

Constraints

Risks

Success Criteria

Scope In / Scope Out

Assumptions

Output format: clean, machine-friendly JSON, ready for further integration.

2.3 Diagrams

Supported diagram types:

Type	Format	Visual Render
Flowchart	Mermaid graph TD	✔
Activity Diagram	Mermaid stateDiagram-v2	✔
Use Case	Mermaid text-only	Limited (no rendered graphic)
2.4 PDF Generation

PDF is generated from an HTML template (Jinja2)

Diagram is embedded into the document

Full BRD is formatted in a corporate, clean style

2.5 Confluence Publishing (Mock)

Simulates sending the final document to Confluence.
(A real API integration can be added if required.)

3. Project Architecture
```
AI-Business-Analyst/
├── backend/
│   ├── main.py
│   ├── requirements/
│   │   ├── dialog_engine.py
│   │   ├── builder.py
│   │   ├── diagram_generator.py
│   │   ├── diagrams.py
│   │   └── document.py
│   ├── utils/
│   │   ├── pdf_generator.py
│   │   └── templates/
│   │       ├── document.html
│   │       └── styles.css
│   └── models/
│       ├── analysis.py
│       ├── dialogs.py
│       └── requirements.py
│
├── data/
│   └── sessions.json
│
├── frontend/
│   ├── app.py
│   └── components/
│       ├── chat.py
│       ├── diagram_view.py
│       ├── pdf_view.py
│       └── requirements_view.py
│
├── .env
├── README.md
└── requirements.txt
```
4. Technologies Used
Backend

FastAPI

Pydantic

Jinja2 Templates

WeasyPrint (PDF generation)

Frontend

Streamlit

Mermaid.js (diagrams)

AI

Gemini API (gemini-2.0-flash)

5. Project Setup
Install Dependencies
```
pip install -r requirements.txt
```

Run Backend
```
uvicorn backend.main:app --reload --port 8001
```

Run Frontend
```
streamlit run frontend/app.py
```

6. Environment Variables

Create a .env file:
```
GEMINI_API_KEY=your_key
MODEL_NAME=gemini-2.0-flash
```





AI Business Analyst
Система автоматизированного сбора бизнес-требований и генерации проектной документации

Хакатон: AI Hackathon ForteBank — Case #4

1. Описание проекта

AI Business Analyst — это интеллектуальная система, которая полностью автоматизирует работу бизнес-аналитика:

ведёт диалог с заказчиком,

собирает и структурирует бизнес-требования,

генерирует BRD-документ,

создаёт диаграммы процессов,

экспортирует всё в PDF или отправляет в Confluence (mock).

Проект снижает трудозатраты BA на 70–80%, убирая ручное составление требований и диаграмм.

Система работает в двух режимах:

Режим	Описание
BASIC	Задаёт строго 7 ключевых вопросов (цель, проблемы, акторы, KPI, риски и т.д.)
DEEP	Генерирует follow-up вопросы до полного понимания задачи
2. Основной функционал
2.1 Диалоговый сбор требований

Контекстное ведение диалога

Поддержка двух режимов: BASIC/DEEP

Управление состоянием сессий

Автоматическая нормализация и структурирование ответов

2.2 Генерация BRD (Business Requirements Document)

Система генерирует готовую структуру BRD:

Goal

Problem Statement

Actors

User Stories

Acceptance Criteria

Business Rules

KPI

Constraints

Risks

Success Criteria

Scope In / Scope Out

Assumptions

Формат результата — чистый JSON, полностью готовый к импорту.

2.3 Диаграммы

Поддерживаются три вида:

Тип	Формат	Поддержка визуализации
Flowchart	Mermaid graph TD	✔
Activity Diagram	stateDiagram-v2	✔
Use Case	Mermaid text only	(визуальный рендер ограничен)
2.4 Генерация PDF

PDF создаётся из HTML-шаблона (Jinja2)

В документ встраивается диаграмма

Полная структура BRD оформляется в корпоративном стиле

2.5 Публикация в Confluence (Mock)

Функция демонстрирует процесс отправки документа.
(Можно подключить реальный Confluence API при необходимости.)

3. Архитектура проекта
```   
AI-Business-Analyst/
├── backend/
│ ├── main.py
│ ├── requirements/
│ │ ├── dialog_engine.py
│ │ ├── builder.py
│ │ ├── diagram_generator.py
│ │ ├── diagrams.py
│ │ └── document.py
│ ├── utils/
│ │ ├── pdf_generator.py
│ │ └── templates/
│ │ ├── document.html
│ │ └── styles.css
│ └── models/
│ ├── analysis.py
│ ├── dialogs.py
│ └── requirements.py
│
├── data/
│ └── sessions.json
│
├── frontend/
│ ├── app.py
│ └── components/
│ ├── chat.py
│ ├── diagram_view.py
│ ├── pdf_view.py
│ └── requirements_view.py
│
├── .env
├── README.md
└── requirements.txt
```

4. Технологии проекта
Backend

FastAPI

Pydantic

Jinja2 Templates

WeasyPrint (PDF generation)

Frontend

Streamlit

Mermaid.js (диаграммы)

AI

Gemini API (gemini-2.0-flash)

5. Запуск проекта
Установка зависимостей
```
pip install -r requirements.txt
```

Запуск Backend
```
uvicorn backend.main:app --reload --port 8001
```

Запуск Frontend
```
streamlit run frontend/app.py
```

6. Переменные окружения

Создать файл .env:
```
GEMINI_API_KEY=your_key
MODEL_NAME=gemini-2.0-flash
```
