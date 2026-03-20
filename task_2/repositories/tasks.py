from typing import List, Optional

from fastapi import Depends
from sqlalchemy.orm import Session

from task_2.core.database import get_db
from task_2.models import TaskModel
from task_2.schemas.tasks import TaskCreate, TaskUpdate


class TaskRepository:
    def __init__(self, db: Session = Depends(get_db)) -> None:
        self.db = db

    def get_all(self) -> List[TaskModel]:
        return self.db.query(TaskModel).all()

    def get_by_id(self, task_id: int) -> Optional[TaskModel]:
        return self.db.query(TaskModel).filter(TaskModel.id == task_id).first()

    def create(self, task_in: TaskCreate) -> TaskModel:
        task_db = TaskModel(**task_in.dict())
        self.db.add(task_db)
        self.db.commit()
        self.db.refresh(task_db)
        return task_db

    def update(self, task_id: int, task_in: TaskUpdate) -> Optional[TaskModel]:
        task_db = self.get_by_id(task_id)
        if not task_db:
            return None

        update_data = task_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task_db, field, value)

        self.db.commit()
        self.db.refresh(task_db)
        return task_db

    def delete(self, task_id: int) -> bool:
        task_db = self.get_by_id(task_id)
        if not task_db:
            return False
        self.db.delete(task_db)
        self.db.commit()
        return True
