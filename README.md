# FastAPI Notes API

**FastAPI Notes API** — это REST API для управления заметками.

Проект создан для изучения FastAPI, SQLAlchemy, работы с базами данных и автоматизированного тестирования.

## Функциональность

* Создание заметок
* Получение одной заметки по ID
* Получение списка всех заметок
* Обновление заметок
* Удаление заметок
* Логирование запросов
* Автоматические тесты с Pytest

## Технологии

* Python 3
* FastAPI
* SQLAlchemy
* SQLite
* Pytest
* Uvicorn

## Установка

Клонировать репозиторий:

```bash
git clone https://github.com/Mikokin/fastapi-notes-api.git
cd fastapi-notes-api
```

Создать виртуальное окружение:

```bash
python -m venv venv
```

Активировать виртуальное окружение:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Запуск проекта

```bash
uvicorn main:app --reload
```

После запуска приложение будет доступно по адресу:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Тестирование

Запуск тестов:

```bash
pytest -v
```

Пример результата:

```text
tests/test_notes.py::test_create_note PASSED
tests/test_notes.py::test_get_note PASSED
tests/test_notes.py::test_get_nonexistent_note PASSED
tests/test_notes.py::test_update_note PASSED
tests/test_notes.py::test_delete_note PASSED
```

## API Endpoints

### Получить все заметки

```http
GET /notes/
```

### Получить заметку по ID

```http
GET /notes/{note_id}
```

### Создать заметку

```http
POST /notes/
```

Пример тела запроса:

```json
{
  "title": "My note",
  "content": "Hello FastAPI"
}
```

### Обновить заметку

```http
PUT /notes/{note_id}
```

Пример тела запроса:

```json
{
  "title": "Updated title",
  "content": "Updated content"
}
```

### Удалить заметку

```http
DELETE /notes/{note_id}
```

## Структура проекта

```text
fastapi-notes-api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── logger.py
├── requirements.txt
│
├── routers/
│   └── notes.py
│
├── tests/
│   └── test_notes.py
│
└── notes.db
```

## Цель проекта

Проект создан для практики разработки REST API на FastAPI и демонстрации навыков backend-разработки:

* Проектирование API
* Работа с базой данных через ORM
* Тестирование API
* Организация структуры проекта
* Работа с Git и GitHub

## Статус проекта

Завершён и готов для демонстрации в портфолио.
