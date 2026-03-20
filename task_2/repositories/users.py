from fastapi import Depends
from pydantic import EmailStr
from sqlalchemy.orm import Session

from task_2.core.database import get_db
from task_2.core.security import hash_password
from task_2.models import User
from task_2.schemas.auth import UserRegistrationSchema


class UserRepository:
    def __init__(self, db: Session = Depends(get_db)) -> None:
        self.db = db

    def create(self, new_user: UserRegistrationSchema) -> User:
        data = new_user.model_dump()
        password = data.pop("password")
        data["hashed_password"] = hash_password(password)
        db_user = User(**data)
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def get_by_email(self, email: str | EmailStr) -> User | None:
        return self.db.query(User).filter(User.email == email).first()

    def get_by_username(self, username: str) -> User | None:
        return self.db.query(User).filter(User.username == username).first()
