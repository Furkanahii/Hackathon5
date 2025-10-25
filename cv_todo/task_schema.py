from typing import List, Optional
from pydantic import BaseModel, Field

class Task(BaseModel):
    title: str = Field(..., description="Kısa görev başlığı")
    description: Optional[str] = None
    category: str = Field("general")
    priority: str = Field("medium")  # low|medium|high
    estimate_min: int = Field(30)
    due_days: int = Field(7)
    evidence: str = Field("summary") # summary|quiz|file

class TodoPlan(BaseModel):
    tasks: List[Task]
    summary: Optional[str] = None
