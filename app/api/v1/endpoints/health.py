from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Vérification de l'état du service")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
