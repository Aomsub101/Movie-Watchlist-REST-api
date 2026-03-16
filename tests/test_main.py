import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.schemas import MovieCreate, MovieUpdate

# ---------------------------------------------------------------------------
# Test database setup (in-memory SQLite, isolated per test)
# ---------------------------------------------------------------------------

TEST_DATABASE_URL = "sqlite://"  # pure in-memory

# StaticPool ensures all connections share the same in-memory DB instance
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

MOVIE_PAYLOAD = {
    "title": "Inception",
    "director": "Christopher Nolan",
    "year": 2010,
    "description": "A thief who steals corporate secrets through dreams.",
}


def _create_movie(payload=None):
    return client.post("/movies", json=payload or MOVIE_PAYLOAD)


# ---------------------------------------------------------------------------
# Milestone 1 – root
# ---------------------------------------------------------------------------


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Movie Watchlist API is running"}


# ---------------------------------------------------------------------------
# Milestone 2 – schema validation
# ---------------------------------------------------------------------------


def test_movie_create_schema_valid():
    movie = MovieCreate(title="Inception", director="Nolan", year=2010)
    assert movie.title == "Inception"
    assert movie.director == "Nolan"
    assert movie.year == 2010
    assert movie.description is None


def test_movie_create_schema_invalid_year():
    with pytest.raises(Exception):
        MovieCreate(title="Old Film", director="Someone", year=1800)


def test_movie_update_rating_without_watched_raises():
    with pytest.raises(Exception):
        MovieUpdate(watched=False, rating=4)


# ---------------------------------------------------------------------------
# Milestone 3 – CREATE
# ---------------------------------------------------------------------------


def test_create_movie_returns_201():
    response = _create_movie()
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Inception"
    assert data["watched"] is False
    assert data["rating"] is None
    assert "id" in data


def test_create_movie_missing_field_returns_422():
    response = client.post("/movies", json={"title": "No Year"})
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# Milestone 3 – READ
# ---------------------------------------------------------------------------


def test_list_movies_empty():
    response = client.get("/movies")
    assert response.status_code == 200
    assert response.json() == []


def test_list_movies_after_create():
    _create_movie()
    response = client.get("/movies")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_movie_by_id():
    created = _create_movie().json()
    response = client.get(f"/movies/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Inception"


def test_get_movie_not_found():
    response = client.get("/movies/9999")
    assert response.status_code == 404


# ---------------------------------------------------------------------------
# Milestone 3 – UPDATE
# ---------------------------------------------------------------------------


def test_update_movie_mark_watched():
    created = _create_movie().json()
    response = client.patch(f"/movies/{created['id']}", json={"watched": True, "rating": 5})
    assert response.status_code == 200
    data = response.json()
    assert data["watched"] is True
    assert data["rating"] == 5


def test_update_movie_not_found():
    response = client.patch("/movies/9999", json={"watched": True})
    assert response.status_code == 404


def test_update_movie_invalid_rating():
    created = _create_movie().json()
    response = client.patch(f"/movies/{created['id']}", json={"rating": 10})
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# Milestone 3 – DELETE
# ---------------------------------------------------------------------------


def test_delete_movie():
    created = _create_movie().json()
    response = client.delete(f"/movies/{created['id']}")
    assert response.status_code == 204
    # confirm gone
    assert client.get(f"/movies/{created['id']}").status_code == 404


def test_delete_movie_not_found():
    response = client.delete("/movies/9999")
    assert response.status_code == 404
