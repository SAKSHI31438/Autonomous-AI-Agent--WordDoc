import os
from datetime import datetime

from docx import Document

from app.config import settings


def generate_word_document(markdown: str) -> str:
    """
    Converts Markdown into DOCX.
    """

    os.makedirs(
        settings.OUTPUT_FOLDER,
        exist_ok=True
    )

    document = Document()

    for line in markdown.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.startswith("# "):

            document.add_heading(
                line.replace("# ", ""),
                level=1
            )

        elif line.startswith("## "):

            document.add_heading(
                line.replace("## ", ""),
                level=2
            )

        else:

            document.add_paragraph(line)

    filename = (
        f"document_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    )

    filepath = os.path.join(
        settings.OUTPUT_FOLDER,
        filename
    )

    document.save(filepath)

    return filepath