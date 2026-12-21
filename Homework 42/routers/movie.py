from fastapi import APIRouter, Depends
from core.database import get_db
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Movie
from schemas import MovieSchema, MovieCreate, MovieUpdate, MovieResponseSchema
from repositories import MovieRepository
from services import MovieService





router = APIRouter(prefix='/movies', tags=['movies'])



@router.get('', response_model=MovieResponseSchema)
async def get_all_movies(db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    result = await movie_serv.get_all_movies()

    return result


@router.get('/{movie_id}', response_model=MovieSchema)
async def get_movies_by_id(movie_id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    result = await movie_serv.get_movie_by_id(movie_id)
    return result



@router.post('', response_model=MovieSchema)
async def create_movie(movie: MovieCreate, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    result = await movie_serv.create_movie(movie)

    return result

@router.patch('/{movie_id}', response_model=MovieSchema)
async def update_movie(movie_id: int, data: MovieUpdate, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    result = await movie_serv.update_movie(movie_id, data)

    return result


@router.delete('/{movie_id}')
async def delete_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    result = await movie_serv.delete_movie(movie_id)
    
    return result

