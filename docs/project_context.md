# Project Context: Movie Watchlist REST API

## 1. MVP Definition (Version 1.0)

The goal is to build a functional REST API to manage a personal movie watchlist using Python and FastAPI.

### Core Features (In-Scope)

* **Create:** Add a movie with `title`, `director`, `year`, and `description`.
* **Read:** Fetch a list of all movies or a single movie by its ID.
* **Update:** Mark a movie as "watched" (boolean) and add a "rating" (1-5).
* **Delete:** Remove a movie from the database.
* **Auto-Docs:** Use FastAPI's built-in Swagger UI (`/docs`) for manual testing.

### Out of Scope (Future Phases)

* User Authentication/Login.
* Integration with external APIs (like TMDB or OMDb).
* Frontend UI (React/Vue).
* Image/Poster uploads.

---

## 2. Tech Stack Selection

* **Language:** Python 3.10+
* **Framework:** FastAPI (Modern, high-performance web framework).
* **Server:** Uvicorn (ASGI server).
* **Database:** SQLite (File-based, no external setup required).
* **ORM:** SQLAlchemy (To map Python classes to database tables).
* **Validation:** Pydantic (Handled natively by FastAPI for data schemas).

---

## 3. Security & Environment

* **Secrets:** No sensitive API keys are required for the local MVP.
* **Environment Variables:** Defined in `.env` (to be created from `.env.example`).
* **Files:**
  * `.gitignore`: Should include `__pycache__/`, `.env`, `.venv/`, and `movies.db`.
  * `.env.example`: Contains `DATABASE_URL=sqlite:///./movies.db`.

---

## 4. Architecture & Directory Structure

```text
movie-watchlist-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # App initialization and routes
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic models for request/response validation
│   ├── database.py      # Database engine and session configuration
│   └── crud.py          # Logic for database operations
├── tests/               # Test suite
│   ├── __init__.py
│   └── test_main.py     # Pytest cases for API endpoints
├── docs/
│   ├── progress.md      # Progress tracking checklist
│   └── project_context.md # This planning document
├── .env.example
├── .gitignore
├── requirements.txt     # Project dependencies
└── README.md
```
