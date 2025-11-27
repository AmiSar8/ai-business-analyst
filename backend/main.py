from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from pydantic import BaseModel

from requirements.dialog_engine import ProDialogEngine
from requirements.builder import build_requirements
from requirements.diagram_generator import generate_diagram
from utils.pdf_generator import generate_pdf


class MessageInput(BaseModel):
    session_id: str
    user_message: str


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

dialog = ProDialogEngine()

# =============================================
#                  DIALOG
# =============================================

@app.get("/chat/start")
def start_dialog(session_id: str, mode: Optional[str] = "basic"):
    first_message = dialog.start_session(session_id, mode)
    return {"message": first_message, "finished": False}


@app.post("/chat/message")
def process_message(data: MessageInput):
    return dialog.process_message(data.session_id, data.user_message)


# =============================================
#      REQUIREMENTS / DIAGRAMS / PDF EXPORT
# =============================================

@app.post("/requirements/build")
def build_document(session_id: str):
    raw = dialog.get_final_data(session_id)
    doc = build_requirements(raw)
    return {"document": doc}


@app.post("/requirements/diagram")
def make_diagram(session_id: str, diagram_type: str = "flowchart"):
    raw = dialog.get_final_data(session_id)
    diagram = generate_diagram(raw, diagram_type)
    return {"diagram": diagram}


@app.post("/requirements/pdf")
def make_pdf(session_id: str, diagram_type: str = "flowchart"):
    raw = dialog.get_final_data(session_id)
    req_doc = build_requirements(raw)

    diagram = generate_diagram(raw, diagram_type)
    mermaid_code = diagram["mermaid_code"]

    pdf_name = f"requirements_{session_id}.pdf"
    pdf_b64 = generate_pdf(req_doc, mermaid_code, pdf_name)

    return {"filename": pdf_name, "pdf": pdf_b64}


@app.post("/requirements/publish_confluence")
def publish_to_confluence(session_id: str):
    raw = dialog.get_final_data(session_id)
    document = build_requirements(raw)

    print("\n=== Publishing to Confluence (MOCK) ===")
    print(document)
    print("======================================\n")

    return {"status": "success", "message": "Документ успешно отправлен (mock)"}
