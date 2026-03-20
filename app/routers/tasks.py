from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


@router.get("/", response_model=List[schemas.TaskResponse], summary="Получить все задачи")
def get_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Возвращает список всех задач.

    - **skip**: количество пропускаемых записей (для пагинации)
    - **limit**: максимальное количество возвращаемых записей
    """
    tasks = crud.get_tasks(db, skip=skip, limit=limit)
    return tasks


@router.get("/{task_id}", response_model=schemas.TaskResponse, summary="Получить задачу по ID")
def get_task(task_id: int, db: Session = Depends(get_db)):
    """
    Возвращает одну задачу по её **ID**.
    """
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return task


@router.post("/", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED, summary="Создать новую задачу")
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """
    Создаёт новую задачу.

    - **title**: заголовок задачи (обязательно)
    - **description**: описание задачи (необязательно)
    - **completed**: статус выполнения (по умолчанию false)
    """
    return crud.create_task(db, task)


@router.put("/{task_id}", response_model=schemas.TaskResponse, summary="Обновить задачу")
def update_task(task_id: int, task_data: schemas.TaskUpdate, db: Session = Depends(get_db)):
    """
    Обновляет существующую задачу по **ID**.
    Можно передавать только те поля, которые нужно обновить.
    """
    updated_task = crud.update_task(db, task_id, task_data)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_200_OK, summary="Удалить задачу")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """
    Удаляет задачу по **ID**.
    """
    deleted_task = crud.delete_task(db, task_id)
    if not deleted_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена"
        )
    return {"message": f"Задача '{deleted_task.title}' успешно удалена"}
