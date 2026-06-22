from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.domain.models import User, UserRole
from app.infrastructure.db.session import get_db
from app.schemas.anomalies import AnomalyAnalysisResponse
from app.services.anomaly_detection import AnomalyDetectionService

router = APIRouter(prefix="/anomalies", tags=["anomalies"])


@router.post("/analyze", response_model=AnomalyAnalysisResponse)
def analyze_anomalies(
    lookback_minutes: int = 120,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> AnomalyAnalysisResponse:
    service = AnomalyDetectionService(db)
    events = service.score_recent_events(lookback_minutes)
    return AnomalyAnalysisResponse(
        services=service.service_scores(events),
        trend=service.trend_buckets(events),
    )

