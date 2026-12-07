# Avenal Backend

API backend construite avec [FastAPI](https://fastapi.tiangolo.com/).

## Prérequis

- Python 3.11+

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env
```

## Lancer le serveur

```bash
uvicorn app.main:app --reload
```

- API : http://localhost:8000
- Documentation Swagger : http://localhost:8000/docs
- Documentation ReDoc : http://localhost:8000/redoc

## Tests

```bash
pytest
```

## Structure

```
app/
├── main.py              # Point d'entrée de l'application
├── core/config.py       # Configuration (variables d'environnement)
└── api/v1/
    ├── router.py        # Routeur principal v1
    └── endpoints/       # Endpoints par domaine
tests/                   # Tests
```
