from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="My FastAPI Application",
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
def get_users(limit: int, name: str = 'Alice'):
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
def get_user_details(user_id: int):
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
def create_user():
    return {'message': 'User created successfully!'}


@app.put("/users/{user_id}")
def update_user(user_id: int):
    return {
        'id': user_id,
        'message': 'User updated successfully!'
    }


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {
        'id': user_id,
        'message': 'User deleted successfully!'
        }