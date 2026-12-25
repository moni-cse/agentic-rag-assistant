
import pytest

from agentic_rag.models.document import Document


def test_create_document():
    document = Document(
        document_id="doc_001",
        source="gmail",
        title="Project deadline update",
        content="The project deadline is January 15.",
        metadata={"sender": "manager@example.com"}
    )

    assert document.document_id == "doc_001"
    assert document.source == "gmail"
    assert document.title == "Project deadline update"


def test_invalid_document_source():
    with pytest.raises(ValueError):
        Document(
            document_id="doc_002",
            source="facebook",
            title="Test",
            content="Some content"
        )


def test_document_default_metadata():
    document = Document(
        document_id="doc_003",
        source="notion",
        title="Project notes",
        content="Project information"
    )

    assert document.metadata == {}
