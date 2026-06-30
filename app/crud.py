import uuid
from collections.abc import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import TaskCreate, UpdateTasks
from app.models import Task

async def create_task(session: AsyncSession, data:TaskCreate)-> Task:
    task = Task()