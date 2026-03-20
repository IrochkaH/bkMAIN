# Todo List API — FastAPI + PostgreSQL

RESTful API для управления задачами, разработанный на FastAPI с хранением данных в PostgreSQL.

## Структура проекта

```
todo_api/
├── main.py              # Точка входа приложения
├── requirements.txt     # Зависимости
├── .env.example         # Пример файла переменных окружения
├── .gitignore
└── app/
    ├── __init__.py
    ├── config.py        # Конфигурация (настройки БД)
    ├── database.py      # Подключение к PostgreSQL
    ├── models.py        # SQLAlchemy модели (таблицы)
    ├── schemas.py       # Pydantic схемы (валидация данных)
    ├── crud.py          # CRUD операции с БД
    └── routers/
        ├── __init__.py
        └── tasks.py     # Эндпоинты /tasks
```

## Структура задачи (Task)

| Поле        | Тип      | Описание                        |
|-------------|----------|---------------------------------|
| id          | int      | Уникальный идентификатор        |
| title       | string   | Заголовок задачи (обязательно)  |
| description | string   | Описание задачи (опционально)   |
| completed   | boolean  | Статус выполнения (default: false) |
| created_at  | datetime | Дата создания (автоматически)   |
| updated_at  | datetime | Дата обновления (автоматически) |

## Эндпоинты API

| Метод  | URL           | Описание                    |
|--------|---------------|-----------------------------|
| GET    | /tasks        | Получить все задачи         |
| GET    | /tasks/{id}   | Получить задачу по ID       |
| POST   | /tasks        | Создать новую задачу        |
| PUT    | /tasks/{id}   | Обновить задачу             |
| DELETE | /tasks/{id}   | Удалить задачу              |

## Настройка и запуск

### 1. Создать базу данных в pgAdmin 4

Открой pgAdmin 4 → правой кнопкой на "Databases" → Create → Database.  
Назови её `todo_db`.

### 2. Клонировать репозиторий

```bash
git clone <ссылка_на_репо>
cd todo_api
```

### 3. Создать виртуальное окружение

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 4. Установить зависимости

```bash
pip install -r requirements.txt
```

### 5. Настроить переменные окружения

Скопируй `.env.example` в `.env` и укажи свои данные:

```bash
cp .env.example .env
```

Отредактируй `.env`:
```
DATABASE_URL=postgresql://postgres:ВАШ_ПАРОЛЬ@localhost:5432/todo_db
```

### 6. Запустить сервер

```bash
uvicorn main:app --reload
```

Сервер запустится на `http://127.0.0.1:8000`

## Документация

После запуска доступна интерактивная документация:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Примеры запросов (Postman)

### Создать задачу (POST /tasks)
```json
{
  "title": "Сдать лабораторную работу",
  "description": "Подготовить отчёт и код",
  "completed": false
}
```

### Обновить задачу (PUT /tasks/1)
```json
{
  "completed": true
}
```
