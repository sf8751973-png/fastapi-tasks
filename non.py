from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)





class TaskSchema(BaseModel):
    id :str
    title : str
    completed : bool

class TaskCreateSchema(BaseModel):
    title: str

class  TaskUpdateschema(BaseModel):
    title : str | None = None
    completed : bool | None = None


tasks : list[TaskSchema] = []



@app.get("/hello-world")
def hello ():
    return {"message":"Hello world"}

@app.get("/tasks")
def read_task()->list[TaskSchema]:
    return tasks

@app.post("/tasks")
def create_task (payload : TaskCreateSchema)-> TaskSchema:
    new_task = TaskSchema(id=str(uuid4()),title =payload.title,completed=False)
    tasks.append(new_task)
    return new_task

@app.patch("/tasks/{task_id}")
def update_task(task_id: str, payload : TaskUpdateschema) -> TaskSchema:
    for task in tasks:
        if task.id == task_id:
            if payload.title is not None:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed

            return task
    raise HTTPException(status_code=404, detail="Задача не найдена")

@app.delete("/tasks/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Задача не найдена ",
    )





