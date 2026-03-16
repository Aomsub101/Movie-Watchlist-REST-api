# Movie Watchlist REST API

A REST API for managing a personal movie watchlist, built with **FastAPI**, **SQLAlchemy**, and **SQLite**.

## Features

- Add movies with title, director, year, and description
- List all movies or fetch a single movie by ID
- Mark a movie as watched and assign a rating (1–5)
- Delete movies from the watchlist
- Auto-generated interactive docs via Swagger UI

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI 0.111 |
| Server | Uvicorn |
| Database | SQLite (file-based) |
| ORM | SQLAlchemy 2.0 |
| Validation | Pydantic v2 |

## Getting Started

**1. Clone and set up the environment**

```bash
git clone <repo-url>
cd Movie_Watchlist_REST_api

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

**2. Configure environment**

```bash
cp .env.example .env
```

The default `.env` uses a local SQLite file (`movies.db`). No changes are needed to run locally.

**3. Run the server**

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive docs: `http://localhost:8000/docs`

## API Reference

### Movies

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/movies` | List all movies |
| `POST` | `/movies` | Add a new movie |
| `GET` | `/movies/{id}` | Get a movie by ID |
| `PATCH` | `/movies/{id}` | Mark as watched / add rating |
| `DELETE` | `/movies/{id}` | Remove a movie |

### Request / Response Examples

**Add a movie** `POST /movies`
```json
{
  "title": "Inception",
  "director": "Christopher Nolan",
  "year": 2010,
  "description": "A thief who steals corporate secrets through dreams."
}
```

**Mark as watched** `PATCH /movies/1`
```json
{
  "watched": true,
  "rating": 5
}
```

**Response shape** (all endpoints returning a movie)
```json
{
  "id": 1,
  "title": "Inception",
  "director": "Christopher Nolan",
  "year": 2010,
  "description": "A thief who steals corporate secrets through dreams.",
  "watched": true,
  "rating": 5
}
```

### Validation Rules

- `year` must be between 1888 and 2100
- `rating` must be between 1 and 5
- `rating` cannot be set while simultaneously setting `watched: false`

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest tests/test_main.py -v
```

Tests use an isolated in-memory SQLite database — no test data is written to `movies.db`.

## Project Structure

```
app/
├── main.py       # FastAPI app, route definitions
├── crud.py       # Database operations
├── models.py     # SQLAlchemy ORM models
├── schemas.py    # Pydantic request/response schemas
└── database.py   # Engine, session, and get_db dependency
tests/
└── test_main.py  # Full endpoint and schema test suite
```
