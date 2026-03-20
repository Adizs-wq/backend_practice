from fastapi import APIRouter, Depends, Response, status

from task_2.schemas.auth import (
    AccessTokenSchema,
    UserInfoSchema,
    UserLoginSchema,
    UserRegistrationSchema,
)
from task_2.services.auth import UserService


auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegistrationSchema, service: UserService = Depends()) -> UserInfoSchema:
    return service.register_user(user)


@auth_router.post("/login", status_code=status.HTTP_200_OK)
def login_user(
    response: Response,
    credentials: UserLoginSchema,
    service: UserService = Depends(),
) -> AccessTokenSchema:
    token = service.authenticate_user(credentials)
    response.set_cookie(key="access_token", value=token.access_token, httponly=True)
    return token
