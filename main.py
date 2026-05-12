# main.py
from typing import Optional

from fastapi import FastAPI
import logging
import sys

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

class Task(BaseModel):
    name: str
    description: Optional[str] = None


@app_hello.get('/tasks')
async def get_tasks():
    task = Task(name='Saving this Video', description='Video')
    logger.info(f'task: {task.name}')
    return {"tasks": task}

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