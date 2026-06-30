from pydantic import BaseModel, EmailStr
import uuid

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: uuid.UUID
    full_name: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True

