from sqlalchemy.ext.asyncio import AsyncSession
from repositories import UserRepository
from schemas import UserCreateSchema,  UserUpdateSchema
from fastapi import HTTPException, status
from core import hash_password


class AuthService:

    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)


    async def get_all_users(self):
        user = await self.repository.get_all_users()

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='there is no users')
        
        return user


    async def get_user_by_id(self, user_id: int):
        user = await self.repository.get_user_by_id(user_id)

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")

        return user



    async def get_user_by_email(self, user_email: str):
        user = await self.repository.get_user_by_email(user_email)

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='user email not found')

        return user

    async def update_users(self, user_id: int, data: UserUpdateSchema):
        user = await self.repository.get_user_by_id(user_id)

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")

        update_data = data.model_dump(exclude_unset=True)

        result = await self.repository.update_users(user_id, update_data)
        
        return result

    async def delete_user(self, user_id: int):
        user = await self.repository.get_user_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='user not found')

        return await self.repository.delete_user(user_id)       
    


    async def create_user(self, user: UserCreateSchema):
        existing = await self.repository.get_user_by_email(user.email)

        if existing is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='email already exists')

        hashed_password = hash_password(user.password)

        user = await self.repository.create_user(name=user.name, email=user.email, hash_password=hashed_password)

        return user