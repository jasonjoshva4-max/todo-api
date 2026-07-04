from sqlalchemy.orm import Session
from app.models.todo import Todo
import uuid

class TodoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, todo: Todo) -> Todo:
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)
        return todo
    
    def get_by_id(self, todo_id: uuid.UUID) -> Todo | None:
        return self.db.query(Todo).filter(Todo.id == todo_id).first()
    
    def delete(self , todo : Todo) -> None:
        self.db.delete(todo)
        self.db.commit()

    def get_all(self , user_id , search , status , priority , page , size):
        query = self.db.query(Todo).filter(Todo.user_id == user_id)
        if search:
            query = query.filter(Todo.title.ilike(f"%{search}%"))
        if status:
            query = query.filter(Todo.status == status)
        if priority:
            query = query.filter(Todo.priority == priority)

        total = query.count()
        items = query.offset((page - 1) *size).limit(size).all()

        return {"items" : items , "total" : total , "page" : page , "size" : size}
    
    
    
    def update(self, todo: Todo, data: dict) -> Todo:
        for key, value in data.items():
            setattr(todo, key, value)
        self.db.commit()
        self.db.refresh(todo)
        return todo
