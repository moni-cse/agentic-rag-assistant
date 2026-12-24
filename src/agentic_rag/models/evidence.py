from datetime import datetime,timezone
from typing import Any, Literal
from pydantic import BaseModel, Field

class Evidence(BaseModel):
    evidence_id: str

    source: Literal[
        "gmail",
        "notion",
        "jira"
    ]
    document_id: str
    content: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict
    )
