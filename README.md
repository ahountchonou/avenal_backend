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
- Santé du service : http://localhost:8000/api/v1/health (renvoie `{"status": "ok"}`)
- Documentation Swagger : http://localhost:8000/docs
- Documentation ReDoc : http://localhost:8000/redoc

## Configuration

La configuration est lue depuis les variables d'environnement ou le fichier `.env` (via `pydantic-settings`).

| Variable | Défaut | Description |
|---|---|---|
| `PROJECT_NAME` | `Avenal Backend` | Nom affiché dans la documentation |
| `DEBUG` | `false` | Mode debug de FastAPI |
| `API_V1_PREFIX` | `/api/v1` | Préfixe des routes de l'API v1 |
| `CORS_ORIGINS` | `["http://localhost:3000"]` | Origines autorisées (liste JSON) |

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
