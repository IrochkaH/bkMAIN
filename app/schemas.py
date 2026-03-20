from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, example="Купить продукты")
    description: Optional[str] = Field(None, example="Молоко, хлеб, яйца")
    completed: bool = Field(default=False)


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255, example="Купить продукты")
    description: Optional[str] = Field(None, example="Молоко, хлеб, яйца")
    completed: Optional[bool] = Field(None, example=True)


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
