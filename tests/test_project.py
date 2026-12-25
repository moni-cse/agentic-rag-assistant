
import pytest

from agentic_rag.models.project import Project


def test_create_project():
    project = Project(
        project_id="proj_001",
        name="AI Chatbot",
        description="Build an intelligent chatbot",
        status="in_progress",
        goals=["Build RAG", "Add memory"],
        document_ids=["doc_001", "doc_002"]
    )

    assert project.name == "AI Chatbot"
    assert project.status == "in_progress"
    assert len(project.goals) == 2


def test_invalid_project_status():
    with pytest.raises(ValueError):
        Project(
            project_id="proj_002",
            name="Test Project",
            description="Testing",
            status="running"
        )


def test_default_project_values():
    project = Project(
        project_id="proj_003",
        name="New Project",
        description="A new project"
    )

    assert project.status == "not_started"
    assert project.goals == []
    assert project.document_ids == []
