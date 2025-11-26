from pydantic import BaseModel,Field,TodoBase,TodoStatus # базовая модель
from typing import Optional # необязательные параметры
from datetime import datetime # работа с временем в пайтон
from enum import Enum # константы

class TodoStatus(str,Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class TodoBase(BaseModel):
    title : str = Field(...,min_length=1,max_length=200, description="Название задачи")
    description: Optional[str] = Field(None,max_length=1000,description="Описание задачи")
    status: TodoStatus = Field(default=TodoStatus.PENDING, description="Статус задачи")

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str]= Field(None,min_length=1,max_length=200)
    description: Optional[str]= Field(None,max_length=1000)
    status: Optional[TodoStatus]= None

class TodoInDB(TodoBase):
    id: int
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes= True

class TodoResponse(TodoInDB):
    """Модель для ответа API(то, что возвращаем клиенту)"""
    pass


