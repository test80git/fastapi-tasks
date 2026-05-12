# schemas.py
from typing import Optional

from pydantic import BaseModel


class STask_Add(BaseModel):
    name: str
    description: Optional[str] = None


class STask(STask_Add):
    id: int


class STaskId(BaseModel):
    ok: bool = True
    task_id: int
