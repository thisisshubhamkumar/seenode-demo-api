# seenode-demo-api

A minimal Task Manager REST API built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL** to demonstrate deploying a Python web service with a managed database on [Seenode](https://seenode.com).

## Endpoints

- `GET /` — API welcome message
- `GET /health` — Health check (verifies database connectivity)
- `POST /tasks` — Create a new task
- `GET /tasks` — List all tasks
- `GET /tasks/{id}` — Retrieve a task by ID
- `DELETE /tasks/{id}` — Delete a task by ID
- `GET /docs` — Interactive Swagger UI

## Local Setup

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

By default, the app uses a local SQLite database (`sqlite:///./tasks.db`). Set `DATABASE_URL` to connect to PostgreSQL (note: with SQLAlchemy 2.1+ and `psycopg2-binary`, use the `postgresql+psycopg2://` prefix):

```bash
export DATABASE_URL="postgresql+psycopg2://user:password@host:5432/dbname"
```

## Seenode Deployment Settings

- **Language:** Python
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `uvicorn main:app --host 0.0.0.0 --port 80`
- **Port:** `80`
- **Environment variable:** `DATABASE_URL` (marked as Secret)
