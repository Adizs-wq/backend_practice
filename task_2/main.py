from fastapi import FastAPI

from task_2.api import auth_router, tasks_router
from task_2.core.database import Base, engine
from task_2 import models


app = FastAPI(title="Task management API")


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/")
async def root() -> dict:
    return {"message": "Task management API is running"}


app.include_router(auth_router)
app.include_router(tasks_router)
