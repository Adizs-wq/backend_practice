from typing import Annotated

from fastapi import Cookie, Depends, HTTPException, Request, status

from task_2.core.security import decode_access_token


def get_current_username(request: Request, access_token: str | None = Cookie(default=None)) -> str:
    token = access_token or request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )

    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
    return str(payload["sub"])


CurrentUser = Annotated[str, Depends(get_current_username)]
