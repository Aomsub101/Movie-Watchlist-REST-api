import logging
from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import Base, engine, get_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Creating database tables")
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Movie Watchlist API",
    description="A REST API to manage a personal movie watchlist.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    logger.info("Root endpoint called")
    return {"message": "Movie Watchlist API is running"}


@app.post("/movies", response_model=schemas.MovieResponse, status_code=201)
def create_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    logger.info("POST /movies title=%r", movie.title)
    return crud.create_movie(db, movie)


@app.get("/movies", response_model=List[schemas.MovieResponse])
def list_movies(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info("GET /movies")
    return crud.get_movies(db, skip=skip, limit=limit)


@app.get("/movies/{movie_id}", response_model=schemas.MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    logger.info("GET /movies/%d", movie_id)
    movie = crud.get_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@app.patch("/movies/{movie_id}", response_model=schemas.MovieResponse)
def update_movie(
    movie_id: int, update: schemas.MovieUpdate, db: Session = Depends(get_db)
):
    logger.info("PATCH /movies/%d", movie_id)
    movie = crud.update_movie(db, movie_id, update)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@app.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    logger.info("DELETE /movies/%d", movie_id)
    movie = crud.delete_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
