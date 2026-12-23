from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select 

from models import User


class UserRepository:
    
    
    def __init__(self, db: AsyncSession):
            self.db = db


    async def get_user_by_email(self, email):
        result = await self.db.scalars(select(User).where(User.email == email))
        user = result.first()
       
        return user

    async def create_user(self, name: str, email: str, hash_password: str):
        user = User(name=name, email=email, hash_password=hash_password)
        self.db.add(user)
        await self.db.commit()

        return user