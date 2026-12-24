from sqlalchemy.orm import Session
from app.core.exceptions import TaskNotFoundError
from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreateSchema, TaskSchema,TaskUpdateSchema


class TaskService:
    def __init__(self,db:Session) ->None:
        self.db = db
        self.task_repository = TaskRepository(db)


    def list_tasks (self) -> list[TaskSchema]:
        task_orm = self.task_repository.get_all()
        return [TaskSchema.model_validate(task)  for task in task_orm]


    def create_task(self, task_create :TaskCreateSchema  ) -> TaskSchema :
        task_orm = self.task_repository.create(title=task_create.title)
        self.db.commit()
        return TaskSchema.model_validate(task_orm)


    def update_task (self,task_id:str, task_update:TaskUpdateSchema) -> TaskSchema :
       task = self.task_repository.get_by_id(task_id=task_id)
       if not task:
           raise TaskNotFoundError (f"Задача {task_id} не найдена")

       if task_update.title is not None:
           task.title = task_update.title
       if task_update.completed is not None:
           task.completed = task_update.completed


       self.db.commit()
       return TaskSchema.model_validate(task)

    def delete_task (self,task_id:str ) -> None:
       task = self.task_repository.get_by_id(task_id=task_id)
       if not task:
           raise TaskNotFoundError(f"Задача {task_id} не найдена")
       self.task_repository.delete(task)
       self.db.commit()























