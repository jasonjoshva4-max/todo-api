from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.schemas.user import UserCreate

class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self , user_create: UserCreate) -> User:
        existing = self.repository.get_by_email(user_create.email)
        if existing:
            raise ValueError("Email Already Exists")
        if not user_create.full_name.strip():
            raise ValueError("Full Name cannot be empty")
        
        hashed_password = user_create.password + "_hashed"

        user = User(
            full_name = user_create.full_name,
            email = user_create.email,
            password_hash = hashed_password
        )

        return self.repository.create(user)