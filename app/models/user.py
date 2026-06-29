from app.db.base import Base
from sqlalchemy import Column , String , Boolean , DateTime 
from sqlalchemy.dialects.postgresql import UUID
import uuid
import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid = True), primary_key = True , default = uuid.uuid4)
    full_name = Column(String , nullable = False)
    email = Column(String ,unique = True , nullable = False , index = True)
    password_hash = Column(String , nullable = False)
    is_active = Column(Boolean , default = True , nullable = False)
    created_at = Column(DateTime , default = datetime.datetime.utcnow)
    updated_at = Column(DateTime , nullable = True , onupdate = datetime.datetime.utcnow)
    

