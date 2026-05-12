# router.py

import logging
import sys
from typing import Annotated

from fastapi import APIRouter, Depends
from repository import TaskRepository
from schemas import STask_Add, STask, STaskId

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Добавляем handler (вывод в консоль)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post('')
async def add_tasks(
        task: Annotated[STask_Add, Depends()],
) -> STaskId:
    task_id = await TaskRepository.add_one(task)
    logger.info(f'task_id: {task_id}')
    return {"ok": True, "task_id": task_id}


@router.get('')
async def get_tasks_all() -> list[STask]:
    tasks = await TaskRepository.find_all()
    logger.info(f'tasks: {tasks}')
    return tasks


@router.get('/')
async def get_tasks_by_id(id: int):
    task = await TaskRepository.find_by_id(id)
    logger.info(f'task: {task}')
    return {"tasks": task}
