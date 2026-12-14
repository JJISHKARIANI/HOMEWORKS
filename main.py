from fastapi import FastAPI
from schema import TaskCreateRequest, Priority,  TaskStatus, TaskCreateResponse, Optional, date
from typing import List

app = FastAPI(
    title="FastAPI Task App",
    version="8.0.0",
    description="This is a task for lecture 39.",
    contact={
        "email":"JJ@example.com"
    }
)

@app.get("/")
def root():
    return {'message': 'Welcome to FastAPI!'}

@app.post("/users-pydantic")
async def create_user_pydantic(data: TaskCreateRequest):
    print(data)
    return {"message": "user created successfully"}

@app.get("/priorities")
async def get_user_priorities():
    return Priority.__members__
   

@app.get("/statuses")
async def get_task_statuses():
    return TaskStatus.__members__

@app.post("/tasks", response_model=TaskCreateResponse)
async def user_response(data: TaskCreateRequest):
    print(data)
    return TaskCreateResponse(**data.dict())

tasks:List[TaskCreateResponse] = [
    TaskCreateResponse(
        title="Test task",
        description="Task description",
        estimated_hours=10,
        task_code="TSK-101",
        priorities=Priority.HIGH,
        task_statuses=TaskStatus.TODO,
        start_date=date(2026, 12, 14),
        due_date=date(2026, 12, 20),
    )
]


@app.get("/tasks")
async def get_tasks(
    priority: Optional[Priority] = None,
    status: Optional[TaskStatus] = None
    ):

    filtered_tasks = tasks

    if priority is None:
        filtered_tasks = [i for i in filtered_tasks if i["priorities"] == priority.value()] 

    if status is None:
        filtered_tasks = [i for i in filtered_tasks if i["task_statuses"] == status.value()]

    return filtered_tasks




    