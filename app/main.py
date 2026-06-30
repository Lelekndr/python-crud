import asyncio
import uuid
from collections.abc import AsyncGenerator
from pydantic import ValidationError
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import init_db, kill_engine, get_session
from app.crud import create_task, get_task, list_tasks, update_task, delete_task
from app.schemas import TaskCreate, TaskRead, UpdateTasks

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await kill_engine()

app = FastAPI(lifespan = lifespan)

async def get_db() ->AsyncGenerator[AsyncSession, None]:
    async with get_session() as session:
        yield session


@app.post("/tasks")
async def create_task_route(
    data: TaskCreate,
    session: AsyncSession = Depends (get_db)
):
    task = await create_task(session, data)
    return task


@app.get("/tasks")
async def list_task_route(
    session: AsyncSession = Depends (get_db)
):
    task = await list_tasks(session)
    return task


@app.get("/tasks/{task_id}")
async def get_task_id(
    task_id: uuid.UUID,
    session: AsyncSession = Depends (get_db)
):
    task = await get_task(session, task_id)
    return task


@app.put("/tasks/{task_id}")
async def update_task_route(
    task_id: uuid.UUID,
    data:UpdateTasks,
    session: AsyncSession = Depends (get_db)
):
    task = await update_task(session,task_id,data)
    return task

@app.delete("/tasks/{task_id}")
async def delete_task_route(
    task_id: uuid.UUID,
    session: AsyncSession = Depends (get_db)
):
    task = await delete_task(session, task_id)
    return task