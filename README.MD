# Создание приложения

## 1.
Создать пустой проект.

создать файл requirements.txt
```text
fastapi==
uvicorn==
sqlalchemy==
aiosqlite==
...
```
## 2.
Создать виртуальное окружение
```bash
python -m venv venv
```
или
```bash
py -m venv venv
```
Активируем виртуальное окружение
```bash
.\venv\Scripts\activate
```
![img.png](img.png)

## 3.
Устанавливаем зависимости
```bash
pip install -r .\requirements.txt
```
![img_1.png](img_1.png)

Обновить
```bash
python.exe -m pip install --upgrade pip
```

## 4.
Создаем файл 
```python
# main.py
from fastapi import FastAPI


app = FastAPI()

@app.get('/hello')
async def get_hello():
    return {"message": "Hello World"}

```
## 5.
Запускаем приложение. 
```bash
python main.py
```
![img_3.png](img_3.png)

В браузере http://127.0.0.1:8000/hello
![img_2.png](img_2.png)

или
```bash
uvicorn main:app --reload
```
где app - имя нашего приложения из app = FastAPI()

## 6.
Разработка приложения

## 7.
Сохранить все зависимости
```bash
pip freeze > requirements.txt
```
