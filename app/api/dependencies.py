from fastapi import Depends                      # "приготовь заранее"
from sqlalchemy.orm import Session               # тип: сеанс базы

from app.db.session import get_db                # открывает базу
from app.services.servises import TaskService


def get_task_service (db :Session = Depends(get_db)) -> TaskService:
    return  TaskService(db)
