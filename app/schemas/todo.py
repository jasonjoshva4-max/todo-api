from pydantic import BaseModel
import uuid
from typing import Optional
from datetime import datetime

class TodoCreate(BaseModel):
    title : str
    description : Optional[str] = None
    priority : Optional[str] = "medium"
    due_date : Optional[datetime] = None
    user_id : uuid.UUID

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None

class TodoResponse(BaseModel):
    id: uuid.UUID
    title: str
    description: Optional[str] 
    status: str
    priority: str
    due_date: Optional[datetime] 
    created_at: datetime
    updated_at: Optional[datetime]
    user_id: uuid.UUID

    class Config:
        from_attributes = True