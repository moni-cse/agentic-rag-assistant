
import json

from agentic_rag.data_sources.json_loader import load_documents


def test_load_documents(tmp_path):
    file_path = tmp_path / "documents.json"

    test_data = [
        {
            "document_id": "doc_001",
            "source": "gmail",
            "title": "Project Update",
            "content": "Deadline is January 15."
        }
    ]

    # Write test data
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(test_data, file)

    # Load documents
    documents = load_documents(file_path)

    # Verify results
    assert len(documents) == 1
    assert documents[0].title == "Project Update"
    assert documents[0].source == "gmail"
    assert isinstance(documents[0], object)
