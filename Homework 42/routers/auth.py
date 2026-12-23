from fastapi import APIRouter, Depends, status
from schemas import UserCreateSchema, UserResponseSchema, UserUpdateSchema
from sqlalchemy.ext.asyncio import AsyncSession
from core import get_db
from services import AuthService


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post('/register', response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreateSchema, db: AsyncSession = Depends(get_db)):
    auth_serv =  AuthService(db)

    user = await auth_serv.create_user(data)

    return user

@router.get(' ', response_model=list[UserResponseSchema])
async def get_all_users(db: AsyncSession = Depends(get_db)):
    auth_serv = AuthService(db)

    user = await auth_serv.get_all_users()

    return user


@router.get('by_email/{user_email}', response_model=UserResponseSchema)
async def get_user_by_email(user_email: str, db: AsyncSession = Depends(get_db)):
    auth_serv =  AuthService(db)

    user = await auth_serv.get_user_by_email(user_email)
    return user


@router.get('/{user_id}', response_model=UserResponseSchema)
async def get_user_by_id(user_id: int, db: AsyncSession = Depends(get_db)):
    auth_serv = AuthService(db)

    user = await auth_serv.get_user_by_id(user_id)

    return user

@router.patch('/{user_id}', response_model=UserResponseSchema)
async def update_users(user_id: int, data: UserUpdateSchema, db: AsyncSession = Depends(get_db)):
    auth_serv = AuthService(db)

    user = await  auth_serv.update_users(user_id ,data)

    return user

@router.delete('/{user_id}', status_code=status.HTTP_204_NO_CONTENT)    
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    auth_serv = AuthService(db)

    user = await auth_serv.delete_user(user_id)
    return user