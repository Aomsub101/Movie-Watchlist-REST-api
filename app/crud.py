import logging
from typing import Optional

from sqlalchemy.orm import Session

from app import models, schemas

logger = logging.getLogger(__name__)


def get_movies(db: Session, skip: int = 0, limit: int = 100):
    logger.info("Fetching movies list (skip=%d, limit=%d)", skip, limit)
    return db.query(models.Movie).offset(skip).limit(limit).all()


def get_movie(db: Session, movie_id: int) -> Optional[models.Movie]:
    logger.info("Fetching movie id=%d", movie_id)
    return db.query(models.Movie).filter(models.Movie.id == movie_id).first()


def create_movie(db: Session, movie: schemas.MovieCreate) -> models.Movie:
    db_movie = models.Movie(**movie.model_dump())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    logger.info("Created movie id=%d title=%r", db_movie.id, db_movie.title)
    return db_movie


def update_movie(
    db: Session, movie_id: int, update: schemas.MovieUpdate
) -> Optional[models.Movie]:
    db_movie = get_movie(db, movie_id)
    if db_movie is None:
        return None

    update_data = update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_movie, field, value)

    db.commit()
    db.refresh(db_movie)
    logger.info("Updated movie id=%d fields=%s", movie_id, list(update_data.keys()))
    return db_movie


def delete_movie(db: Session, movie_id: int) -> Optional[models.Movie]:
    db_movie = get_movie(db, movie_id)
    if db_movie is None:
        return None
    db.delete(db_movie)
    db.commit()
    logger.info("Deleted movie id=%d", movie_id)
    return db_movie
