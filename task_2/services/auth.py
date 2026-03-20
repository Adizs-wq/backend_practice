from fastapi import Depends, HTTPException, status

from task_2.core.security import create_access_token, verify_password
from task_2.repositories import UserRepository
from task_2.schemas.auth import (
    AccessTokenSchema,
    UserInfoSchema,
    UserLoginSchema,
    UserRegistrationSchema,
)


class UserService:
    def __init__(self, repository: UserRepository = Depends()) -> None:
        self.repo = repository

    def register_user(self, user: UserRegistrationSchema) -> UserInfoSchema:
        if self.repo.get_by_username(user.username) or self.repo.get_by_email(user.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User already exists",
            )

        db_user = self.repo.create(user)
        return UserInfoSchema(id=db_user.id, username=db_user.username, email=db_user.email)

    def authenticate_user(self, credentials: UserLoginSchema) -> AccessTokenSchema:
        db_user = self.repo.get_by_username(credentials.username)
        if not db_user or not verify_password(credentials.password, db_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
            )

        token = create_access_token({"sub": db_user.username})
        return AccessTokenSchema(access_token=token, token_type="bearer")
