from fastapi import FastAPI, HTTPException, Request
from typing import Any
from schemas import UserCreateRequest, UserRole, UserPermissionRequest, UserCreateResponse


app = FastAPI(
    title="My FastAPI App",
    version="1.0.0",
    description="This is a sample FastAPI application for demonstration purposes.",
    contact={
        'email': 'john@gmail.com'
    }
)

@app.get("/")
def root():
    return {'message': 'Welcome to FastAPI!'}


@app.get("/users")
async def get_users(limit: int, name: str = 'Alice'):
    users = [
        {'id': 1, 'name': 'John'},
        {'id': 2, 'name': 'Jane'},
        {'id': 3, 'name': 'Alice'},
        {'id': 4, 'name': 'Bob'},
        {'id': 5, 'name': 'Charlie'},
        {'id': 6, 'name': 'David'},
        {'id': 7, 'name': 'Eva'},
        {'id': 8, 'name': 'Frank'},
        {'id': 9, 'name': 'Grace'},
        {'id': 10, 'name': 'Hannah'}
    ]

    # return users[:limit]

    user_with_name = None
    for user in users:
        if user['name'] == name:
            user_with_name = user

    if not user_with_name:
        raise HTTPException(status_code=404, detail=f"User with name '{name}' not found.")

    return user_with_name


@app.get("/users/{user_id}")
async def get_user_details(user_id: int):
    users = [
        {'id': 1, 'name': 'John'},
        {'id': 2, 'name': 'Jane'},
        {'id': 3, 'name': 'Alice'},
        {'id': 4, 'name': 'Bob'},
        {'id': 5, 'name': 'Charlie'},
        {'id': 6, 'name': 'David'},
        {'id': 7, 'name': 'Eva'},
        {'id': 8, 'name': 'Frank'},
        {'id': 9, 'name': 'Grace'},
        {'id': 10, 'name': 'Hannah'}
    ]

    user_with_id = None
    for user in users:
        if user['id'] == user_id:
            user_with_id = user

    if not user_with_id:
        raise HTTPException(status_code=404, detail=f"User with ID '{user_id}' not found.")

    return user_with_id


@app.post("/users")
async def create_user(data: dict):
    print(data)
    return {'message': 'User created successfully!'}


@app.post("/users-any")
async def create_user_any(data: Any):
    print(data)
    return {'message': 'User created successfully!'}


@app.post("/users-request")
async def create_user_request(data: Request):
    json_obj = await data.json()

    if 'name' not in json_obj.keys():
        return {'error': 'You must enter your name'}
    
    if 'age' not in json_obj.keys():
        return {'error': 'You must enter your age'}
    
    print(json_obj)
    return {'message': 'User created successfully!'}


@app.post("/users-pydantic", response_model=UserCreateResponse)
async def create_user_pydantic(data: UserCreateRequest):
    print(data)
    return UserCreateResponse(**data.dict())


@app.put("/users/{user_id}")
async def update_user(user_id: int):
    return {
        'id': user_id,
        'message': 'User updated successfully!'
    }


@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    return {
        'id': user_id,
        'message': 'User deleted successfully!'
        }


@app.get('/roles')
async def get_user_roles():
    return UserRole.__members__


@app.post('/permissions')
async def create_permissions(data: UserPermissionRequest):
    return data