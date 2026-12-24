import pytest

from datetime import datetime,timezone

from src.agentic_rag.models.evidence import Evidence

def test_create_evidence():
    evidence = Evidence(
        evidence_id="ev_001",
        source="gmail",
        document_id="email_101",
        content="Project deadline changed to January 15.",
        timestamp=datetime.now(timezone.utc),
        metadata={
            "Project": "chatbot"
        }
    )
    assert evidence.source == "gmail"
    assert evidence.document_id == "email_101"

def test_invalid_source():
    with pytest.raises(ValueError):
        Evidence(
            evidence_id="ev_002",
            source="facebook",
            document_id="123",
            content="Some information"
        )