# Learning Roadmap API

A RESTful API built with Python and FastAPI for managing learning roadmap items.

## Features

- Create roadmap items
- Get all roadmap items
- Get a roadmap item by ID
- Update roadmap items
- Delete roadmap items
- Request validation using Pydantic
- Unit/API testing using pytest
- Separate test database
- Environment-based configuration
- Docker containerization
- Swagger/OpenAPI documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- Docker
- Uvicorn

## Project Structure

```text
app/
├── core/
│   └── config.py
├── database/
│   └── connection.py
├── models/
│   └── roadmap.py
├── schemas/
│   └── roadmap.py
├── routes/
│   └── roadmap.py
└── main.py

tests/
├── conftest.py
└── test_api.py