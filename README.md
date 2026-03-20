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
```
