# main.py

import logging
import sys
from contextlib import asynccontextmanager

from database import create_tables, delete_tables
from fastapi import FastAPI
from router import router as tasks_router

# Создаём логгер
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Добавляем handler (вывод в консоль)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    logger.info('БД очищена')
    await create_tables()
    logger.info('lifespan start')
    yield
    logger.info("Выключение")


app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)


#
# @app.get('/hello')
# async def hello():
#     logger.info('hello')
#     return {"message": "Hello World"}
#
#
# @app.get('/')
# async def root():
#     logger.info('Root endpoint called')
#     return {"message": "FastAPI работает!"}


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=5000)  # запуск сервера на port 5000

# Запуск: python main.py
