from datetime import datetime,timezone

from typing import Any,Literal
from pydantic import BaseModel,Field

class Document(BaseModel):
    document_id: str
    source: Literal["gmail","notion","jira"]
    title: str
    content: str
    created_at: datetime = Field(
        default_factory= lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = Field(
            default_factory= lambda: datetime.now(timezone.utc)
    )
    metadata: dict[str,Any]=Field(default_factory=dict)