# main.py
from asyncio import tasks
from typing import Optional, Annotated

from fastapi import FastAPI
import logging
import sys

from fastapi.params import Depends
from pydantic import BaseModel

# Создаём логгер
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Добавляем handler (вывод в консоль)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)

app_hello = FastAPI()


class STask_Add(BaseModel):
    name: str
    description: Optional[str] = None

class Task(STask_Add):
    id: int


tasks=[]

@app_hello.post('/tasks')
async def add_tasks(task: Annotated[STask_Add, Depends()]):
    tasks.append(task)
    logger.info(f'task: {tasks}')
    return {"ok": True}

@app_hello.get('/tasks')
async def get_tasks():
    logger.info(f'task: {tasks}')
    return {"tasks": tasks}


@app_hello.get('/hello')
async def hello():
    logger.info('hello')
    return {"message": "Hello World"}


@app_hello.get('/')
async def root():
    logger.info('Root endpoint called')
    return {"message": "FastAPI работает!"}


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app_hello, host='127.0.0.1', port=5000)  # запуск сервера на port 5000

# Запуск: python main.py