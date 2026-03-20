from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from task_2.api.deps import CurrentUser
from task_2.schemas.tasks import Task, TaskCreate, TaskUpdate
from task_2.services.tasks import TaskService


tasks_router = APIRouter(prefix="/tasks", tags=["tasks"])


@tasks_router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_in: TaskCreate,
    current_user: CurrentUser,
    service: TaskService = Depends(),
) -> Task:
    return service.create_task(task_in)


@tasks_router.get("/", response_model=List[Task])
async def list_tasks(
    current_user: CurrentUser,
    service: TaskService = Depends(),
) -> List[Task]:
    return service.list_tasks()


@tasks_router.get("/{task_id}", response_model=Task)
async def get_task(
    task_id: int,
    current_user: CurrentUser,
    service: TaskService = Depends(),
) -> Task:
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@tasks_router.put("/{task_id}", response_model=Task)
async def update_task(
    task_id: int,
    task_in: TaskUpdate,
    current_user: CurrentUser,
    service: TaskService = Depends(),
) -> Task:
    task = service.update_task(task_id, task_in)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@tasks_router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    current_user: CurrentUser,
    service: TaskService = Depends(),
) -> None:
    deleted = service.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return None
