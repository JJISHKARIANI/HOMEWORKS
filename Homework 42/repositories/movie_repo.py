from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select 
from models.movie import Movie


class MovieRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_movies(self):
        select_all = select(Movie).where(Movie.is_deleted.is_(False))
        result = await self.db.scalars(select_all)  

        return result.all()

    async def get_movie_by_id(self, movie_id: int):
        select_user = select(Movie).where(Movie.id == movie_id, Movie.is_deleted.is_(False))
        result = await self.db.scalars(select_user) 

        user = result.first() 
        return user


    async def create_movie(self, title: str, director: str, release_year: int, duration_minutes: int, is_deleted: bool):
        new_movie = Movie(title=title, director=director, release_year=release_year, duration_minutes=duration_minutes, is_deleted=is_deleted)

        self.db.add(new_movie)
        await self.db.commit()
        await self.db.refresh(new_movie)
        return new_movie

    async def update_movies(self, movie_id: int, update_data: dict):
        movie = await self.get_movie_by_id(movie_id)

        
        for field, value in update_data.items():
            setattr(movie, field, value)

        await self.db.commit()
        await self.db.refresh(movie)
        return movie    
       

    async def delete_movie(self, movie_id: int):
        movie = await self.get_movie_by_id(movie_id)
    
                
        movie.is_deleted = True
        await self.db.commit()
        return movie        


    