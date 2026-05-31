# FastAPI Notes API

REST API для управления заметками.

## Стек

- Python
- FastAPI
- SQLite
- SQLAlchemy

## Возможности

- Создание заметок
- Получение списка заметок
- Получение заметки по ID
- Обновление заметки
- Удаление заметки

## Запуск

```bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

Swagger:

http://127.0.0.1:8000/docs
