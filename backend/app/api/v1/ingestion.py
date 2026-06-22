from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.domain.models import User, UserRole
from app.infrastructure.db.session import get_db
from app.schemas.logs import IngestionResponse, LogBatchCreate, LogEventCreate
from app.services.ingestion import IngestionService

router = APIRouter(prefix="/ingest", tags=["ingestion"])


@router.post("/logs", response_model=IngestionResponse)
def ingest_log(
    payload: LogEventCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> IngestionResponse:
    IngestionService(db).ingest_batch([payload])
    return IngestionResponse(accepted=1, indexed=1)


@router.post("/logs/batch", response_model=IngestionResponse)
def ingest_batch(
    payload: LogBatchCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> IngestionResponse:
    persisted = IngestionService(db).ingest_batch(payload.events)
    return IngestionResponse(accepted=len(persisted), indexed=len(persisted))


@router.post("/logs/simulate-stream", response_model=IngestionResponse)
def simulate_stream(
    service: str = "checkout-api",
    count: int = 25,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> IngestionResponse:
    now = datetime.now(UTC)
    levels = ["INFO", "INFO", "WARN", "ERROR", "CRITICAL"]
    events = [
        LogEventCreate(
            service=service,
            timestamp=now - timedelta(seconds=count - index),
            level=levels[index % len(levels)],
            message=f"synthetic stream event {index} for {service}",
            trace_id=f"trace-{index // 4}",
            attributes={"source": "stream-simulator", "sequence": index},
        )
        for index in range(max(1, min(count, 500)))
    ]
    persisted = IngestionService(db).ingest_batch(events)
    return IngestionResponse(accepted=len(persisted), indexed=len(persisted))

