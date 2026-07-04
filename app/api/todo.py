from fastapi import APIRouter , Depends, HTTPException  
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.repositories.todo_repository import TodoRepository
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.services.todo_service import TodoService
import uuid

router = APIRouter(prefix="/todos", tags=["todos"])

@router.post("/", response_model=TodoResponse, status_code=201)
def create_todo(data: TodoCreate, db: Session = Depends(get_db)):
    service = TodoService(TodoRepository(db))
    return service.create_todo(data)

@router.get("/", response_model=dict)
def get_todos(
    user_id: uuid.UUID,
    search: str | None = None,
    status: str | None = None,
    priority: str | None = None,
    page: int = 1,
    size: int = 10,
    db: Session = Depends(get_db)
):
    service = TodoService(TodoRepository(db))
    return service.get_all_todos(user_id, search, status, priority, page, size)

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(user_id : uuid.UUID , search : str | None , status : str | None , priority : str | None , page : int = 1 , size : int = 10 , db : Session = Depends(get_db)):
    service = TodoService(TodoRepository(db))
    todo = service.get_todo_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{todo_id}", response_model = TodoResponse)
def update_todo(todo_id : uuid.UUID , data : TodoUpdate , db : Session = Depends(get_db)):
    service = TodoService(TodoRepository(db))
    todo = service.get_todo_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return service.update_todo(todo, data)

@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id : uuid.UUID , db : Session = Depends(get_db)):
    service = TodoService(TodoRepository(db))
    todo = service.get_todo_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    service.delete_todo(todo)
    return None


