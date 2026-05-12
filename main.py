# main.py
from fastapi import FastAPI
import logging
import sys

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
    uvicorn.run(app_hello, host='0.0.0.0', port=5000)  # запуск сервера на port 5000

# Запуск: python main.py