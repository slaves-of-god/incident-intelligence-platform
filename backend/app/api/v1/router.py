from fastapi import APIRouter

from app.api.v1 import anomalies, auth, ingestion

router = APIRouter()
router.include_router(auth.router)
router.include_router(ingestion.router)
router.include_router(anomalies.router)


@router.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "incident-intelligence-api"}
