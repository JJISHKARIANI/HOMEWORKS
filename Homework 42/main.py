from fastapi import FastAPI
from routers import movie_router, auth_router


app = FastAPI()

app.include_router(movie_router)
app.include_router(auth_router)