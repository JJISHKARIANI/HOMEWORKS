from pydantic import BaseModel, Field,  model_validator
from typing import Optional
from enum import Enum
from datetime import date

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progess"
    DONE = "done"    

class TaskCreateRequest(BaseModel):    
    title: str
    description: Optional[str] = Field(max_length=500)
    estimated_hours: int = Field(ge=0, le=100)
    task_code: str = Field(
        pattern=r"^TSK-\d{3}$",
        examples=["TSK-101"]
    )
    priorities: Priority = Priority.LOW
    task_statuses: TaskStatus = TaskStatus.TODO
    start_date: date
    due_date: date


    @model_validator(mode="after")
    def check_date(self):
        if self.start_date > self.due_date:
            raise ValueError("Start Date can't be after Due Date") 
        
        return self


class TaskCreateResponse(BaseModel):
    title: str
    description: Optional[str] = Field(max_length=500)
    estimated_hours: int = Field(ge=0, le=100)
    task_code: str = Field(
        pattern=r"^TSK-\d{3}$",
        examples=["TSK-101"]
    )
    priorities: Priority = Priority.LOW
    task_statuses: TaskStatus = TaskStatus.TODO
    start_date: date
    due_date: date
    
   