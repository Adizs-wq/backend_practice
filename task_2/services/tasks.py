from __future__ import annotations

from typing import List, Optional

from fastapi import Depends

from task_2.repositories import TaskRepository
from task_2.schemas.tasks import Task, TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, repository: TaskRepository = Depends()) -> None:
        self.repo = repository

    def list_tasks(self) -> List[Task]:
        tasks_db = self.repo.get_all()
        return [Task.model_validate(task) for task in tasks_db]

    def get_task(self, task_id: int) -> Optional[Task]:
        task_db = self.repo.get_by_id(task_id)
        if not task_db:
            return None
        return Task.model_validate(task_db)

    def create_task(self, task_in: TaskCreate) -> Task:
        task_db = self.repo.create(task_in)
        return Task.model_validate(task_db)

    def update_task(self, task_id: int, task_in: TaskUpdate) -> Optional[Task]:
        task_db = self.repo.update(task_id, task_in)
        if not task_db:
            return None
        return Task.model_validate(task_db)

    def delete_task(self, task_id: int) -> bool:
        return self.repo.delete(task_id)


task_service = TaskService()
