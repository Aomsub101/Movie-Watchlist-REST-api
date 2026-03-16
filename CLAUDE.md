# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A REST API for managing a personal movie watchlist, built with Python/FastAPI + SQLite. See `docs/project_context.md` for full specs and `docs/progress.md` for milestone tracking.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn app.main:app --reload

# Run all tests
pytest

# Run a single test file
pytest tests/test_main.py

# Run a specific test by name
pytest tests/test_main.py::test_function_name -v
```

API auto-docs available at `http://localhost:8000/docs` when server is running.

## Environment Setup

Copy `.env.example` to `.env` before running:
```bash
cp .env.example .env
```

The `.env` contains `DATABASE_URL=sqlite:///./movies.db`.

## Architecture

```
app/
├── main.py       # FastAPI app init, route registration, lifespan
├── database.py   # SQLAlchemy engine, SessionLocal, get_db dependency
├── models.py     # SQLAlchemy ORM models (DB tables)
├── schemas.py    # Pydantic models (request/response validation)
└── crud.py       # All database operations (no business logic in routes)
tests/
└── test_main.py  # Pytest cases using TestClient with an in-memory SQLite DB
```

**Data flow:** Route in `main.py` → calls function in `crud.py` → uses `models.py` for DB operations → validates input/output with `schemas.py`.

Tests use FastAPI's `TestClient` with a separate in-memory SQLite database to avoid polluting `movies.db`.

## Workflow Rules (from `docs/executor.md`)

- Work on **one milestone at a time** per `docs/progress.md`
- After completing each milestone: update `docs/progress.md` (change `[ ]` to `[x]`), present a summary, and **stop** — wait for "Tests passed, proceed." before continuing
- Every functional code change must have a corresponding test written immediately
- Ask for explicit permission before dropping tables, deleting files, or rewriting major components
