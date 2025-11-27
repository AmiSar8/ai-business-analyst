from pathlib import Path
from jinja2 import Environment, FileSystemLoader
import pdfkit
import base64

WKHTML_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=WKHTML_PATH)

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"

env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))

def generate_pdf(requirements: dict, mermaid_code: str = None, output_path="requirements.pdf"):

    template = env.get_template("document.html")

    html = template.render(
        goal=requirements.get("goal", ""),
        problem_statement=requirements.get("problem_statement", ""),
        actors=requirements.get("actors", []),
        kpi=requirements.get("kpi", []),
        constraints=requirements.get("constraints", []),
        risks=requirements.get("risks", []),
        success_criteria=requirements.get("success_criteria", ""),
        business_rules=requirements.get("business_rules", []),
        user_stories=requirements.get("user_stories", []),
        acceptance_criteria=requirements.get("acceptance_criteria", []),
        scope_in=requirements.get("scope_in", []),
        scope_out=requirements.get("scope_out", []),
        assumptions=requirements.get("assumptions", []),
        mermaid_code=mermaid_code,
    )

    # Сохраняем HTML для отладки
    html_file = Path(output_path).with_suffix(".html")
    html_file.write_text(html, encoding="utf-8")

    options = {
        "encoding": "UTF-8",
        "enable-local-file-access": "",
        "quiet": "",
        "javascript-delay": "500",
        "no-stop-slow-scripts": "",
    }

    pdfkit.from_string(html, output_path, configuration=config, options=options)

    # читаем PDF как bytes
    pdf_bytes = Path(output_path).read_bytes()

    # возвращаем base64 для API
    return base64.b64encode(pdf_bytes).decode("utf-8")
