# backend/requirements/document.py

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

def generate_pdf(requirements: dict, output="document.pdf"):
    env = Environment(loader=FileSystemLoader("backend/utils/templates"))
    template = env.get_template("doc_template.html")

    html_content = template.render(req=requirements)
    HTML(string=html_content).write_pdf(output)

    return output
