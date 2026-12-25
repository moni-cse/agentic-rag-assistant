
from pathlib import Path

from agentic_rag.data_sources.json_loader import load_documents
from agentic_rag.models.document import Document


def test_load_all_sources():
    project_root = Path(__file__).resolve().parent.parent

    files = [
        project_root / "data/gmail/emails.json",
        project_root / "data/notion/pages.json",
        project_root / "data/jira/issues.json",
    ]

    all_documents = []

    for file_path in files:
        documents = load_documents(file_path)
        all_documents.extend(documents)

    assert len(all_documents) > 0

    assert all(
        isinstance(doc, Document)
        for doc in all_documents
    )

    sources = {doc.source for doc in all_documents}

    assert sources == {"gmail", "notion", "jira"}
