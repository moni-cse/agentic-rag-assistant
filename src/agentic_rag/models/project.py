from datetime import date,datetime,timezone

from pydantic import BaseModel,Field
from typing import Literal

class Project(BaseModel):
    project_id: str
    name: str
    description: str
    status: Literal[ "not_started","in_progress","completed","on_hold"]="not_started"
    goals: list[str]=Field(default_factory=list)
    start_date: date | None=None
    target_date: date | None=None
    document_ids:list[str]=Field(default_factory=list)
    created_at: datetime=Field(
        default_factory= lambda: datetime.now(timezone.utc)
    )