import json
from pathlib import Path
from agentic_rag.models.document import Document

def load_documents(fileName:str):
    file_dp = Path(fileName)
    with file_dp.open("r",encoding="utf-8") as file:
        data=json.load(file)
    documents = []
    for d in data:
        documents.append(Document(**d))

    return documents