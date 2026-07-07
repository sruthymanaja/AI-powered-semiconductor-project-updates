from pydantic import BaseModel
from typing import List, Optional


# -----------------------------
# REQUEST MODEL
# -----------------------------
class ProjectRequest(BaseModel):
    project_name: str


# -----------------------------
# RESPONSE MODEL
# -----------------------------
class ProjectResponse(BaseModel):
    project_name: str
    current_status: str
    timeline: List[str]
    epc: List[str]
    designers: List[str]
    key_updates: List[str]
    sources: Optional[List[str]] = []
    confidence_score: int