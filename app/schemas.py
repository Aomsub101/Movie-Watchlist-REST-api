from typing import Optional

from pydantic import BaseModel, Field, field_validator


class MovieCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    director: str = Field(..., min_length=1, max_length=255)
    year: int = Field(..., ge=1888, le=2100)  # first film ever made was 1888
    description: Optional[str] = None


class MovieUpdate(BaseModel):
    watched: Optional[bool] = None
    rating: Optional[int] = Field(default=None, ge=1, le=5)

    @field_validator("rating")
    @classmethod
    def rating_requires_watched(cls, v, info):
        # Pydantic v2: info.data contains already-validated fields
        if v is not None and info.data.get("watched") is False:
            raise ValueError("Cannot set a rating while marking as unwatched")
        return v


class MovieResponse(BaseModel):
    id: int
    title: str
    director: str
    year: int
    description: Optional[str]
    watched: bool
    rating: Optional[int]

    model_config = {"from_attributes": True}
