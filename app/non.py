from fastapi import FastAPI, HTTPException, status,Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker, Session
from contextlib import asynccontextmanager
from app.models.base import Base
from app.models.task import TaskORM
from app.models.category import CategoryORM
from app.schemas.task import TaskSchema, TaskCreateSchema, TaskUpdateSchema,CategorySchema, CategoryCreateSchema, CategoryUpdateschema
from app.db.session import engine, get_db
from app.api.routers.task import router as task_router

@asynccontextmanager
async def lifespan (_:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield







app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(task_router)
















@app.get("/hello-world")
def hello ():
    return {"message":"Hello world"}

