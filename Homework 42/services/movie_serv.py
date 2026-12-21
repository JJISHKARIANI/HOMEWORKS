from sqlalchemy.ext.asyncio import AsyncSession
from repositories.movie_repo import MovieRepository
from fastapi import HTTPException, status
from models.movie import Movie 
from sqlalchemy import select 
from schemas.schemas import MovieCreate, MovieUpdate


class MovieService:
    def __init__(self, db: AsyncSession):
        self.repository = MovieRepository(db)

    async def get_all_movies(self):
        movie = await self.repository.get_all_movies()

        return movie


    async def get_movie_by_id(self, movie_id: int):
        movie = await self.repository.get_movie_by_id(movie_id)    


        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="movie not found")

        return movie


    
    
    async def create_movie(self, data: MovieCreate):
        return await self.repository.create_movie(
            title=data.title,
            director=data.director,
            release_year=data.release_year,
            duration_minutes=data.duration_minutes
        )   
    
    
    
    
    
    async def update_movie(self, movie_id: int, data: MovieUpdate):
        movie = await self.repository.get_movie_by_id(movie_id)
        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="movie not found")


        update_data = data.model_dump(exclude_unset=True)
        return await self.repository.update_movies(movie_id, update_data)



    async def delete_movie(self, movie_id: int):
        movie = await self.repository.get_movie_by_id(movie_id)
        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="movie not found")
        
        return await self.repository.delete_movie(movie)    
