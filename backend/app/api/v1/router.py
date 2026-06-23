from fastapi import APIRouter

from app.api.v1 import anomalies, auth, demo, incidents, ingestion, reports

router = APIRouter()
router.include_router(auth.router)
router.include_router(ingestion.router)
router.include_router(anomalies.router)
router.include_router(incidents.router)
router.include_router(reports.router)
router.include_router(demo.router)


@router.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "incident-intelligence-api"}


api_router = router
