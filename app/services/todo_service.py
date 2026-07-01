from app.repositories.todo_repository import TodoRepository
from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate
import uuid

class TodoService:
    
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def create_todo(self, todo_create: TodoCreate) -> Todo:
        todo = Todo(
            title=todo_create.title,
            description=todo_create.description,
            priority=todo_create.priority,
            due_date=todo_create.due_date,
            user_id=todo_create.user_id
        )
        return self.repository.create(todo)

    def get_todo_by_id(self, todo_id: uuid.UUID) -> Todo | None:
        return self.repository.get_by_id(todo_id)

    def delete_todo(self, todo: Todo) -> None:
        self.repository.delete(todo)

    def get_all_todos(self, user_id: uuid.UUID) -> list[Todo]:
        return self.repository.get_all(user_id)

    def update_todo(self, todo: Todo, todo_update: TodoUpdate) -> Todo:
        update_data = todo_update.model_dump(exclude_unset=True)
        return self.repository.update(todo, update_data)
