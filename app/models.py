from sqlalchemy import Boolean, Column, Integer, String, Text

from app.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    director = Column(String(255), nullable=False)
    year = Column(Integer, nullable=False)
    description = Column(Text, nullable=True)
    watched = Column(Boolean, default=False, nullable=False)
    rating = Column(Integer, nullable=True)  # 1–5, only set when watched
