from datetime import datetime

from app.db.base import Base
from sqlalchemy import Column , String , DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import ForeignKey
import uuid

class Todo(Base):
    __tablename__ = "todos"
    id = Column(UUID(as_uuid = True), primary_key = True , default = uuid.uuid4)
    title = Column(String , nullable = False)
    description = Column(String , nullable = True)
    status = Column(String , nullable = False , default = "pending")
    priority = Column(String , nullable = False , default = "medium")
    due_date = Column(DateTime , nullable = True)
    created_at = Column(DateTime , default = datetime.utcnow)
    updated_at = Column(DateTime , nullable = True , onupdate = datetime.utcnow)
    user_id = Column(UUID(as_uuid = True), ForeignKey("users.id"), nullable = False)
        




    
    
