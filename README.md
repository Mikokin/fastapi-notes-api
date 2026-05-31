# FastAPI Notes API

REST API для управления заметками, разработанный на FastAPI.

## Технологии

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Swagger/OpenAPI
- Git

## Возможности

- Создание заметки
- Получение списка заметок
- Получение заметки по ID
- Обновление заметки
- Удаление заметки

## Структура проекта

```text
fastapi-notes/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
│
└── routers/
    └── notes.py
```

## Установка

Создать виртуальное окружение:

```bash
python -m venv venv
```

Активировать:

```bash
venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Запустить сервер:

```bash
uvicorn main:app --reload
```

## Swagger

После запуска:

```text
http://127.0.0.1:8000/docs
```

## Реализованный CRUD

| Метод | Endpoint |
|---------|---------|
| POST | /notes |
| GET | /notes |
| GET | /notes/{id} |
| PUT | /notes/{id} |
| DELETE | /notes/{id} |
