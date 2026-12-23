from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select 

from models import User


class UserRepository:
    
    
    def __init__(self, db: AsyncSession):
            self.db = db


    async def get_all_users(self):
        result = await self.db.scalars(select(User))
        user = result.all()
        return user

    async def get_user_by_id(self, user_id: int):
        result =  await self.db.scalars(select(User)).where(User.id == user_id)
        user =  result.first()
        return user

    async def update_users(self, user_id: int, update_data: dict ):
        user = await self.get_user_by_id(user_id)

        for field, value in update_data.items():
            setattr(user, field, value)

        await self.db.commit()
        await self.db.refresh(user)
        return user
          

    async def get_user_by_email(self, email):
        result = await self.db.scalars(select(User).where(User.email == email))
        user = result.first()
       
        return user

    async def create_user(self, name: str, email: str, hash_password: str):
        user = User(name=name, email=email, hash_password=hash_password)
        self.db.add(user)
        await self.db.commit()

        return user


    async def delete_user(self, user_id: int):
        user = await self.get_user_by_id(user_id)
        if user is None:
            return False

        self.db.delete(user)
        await self.db.commit()
        return user