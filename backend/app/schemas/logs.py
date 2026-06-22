from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class LogEventCreate(BaseModel):
    service: str = Field(min_length=1, max_length=120)
    timestamp: datetime
    level: str = Field(pattern="^(DEBUG|INFO|WARN|ERROR|CRITICAL)$")
    message: str = Field(min_length=1, max_length=4096)
    trace_id: str | None = Field(default=None, max_length=120)
    span_id: str | None = Field(default=None, max_length=120)
    attributes: dict[str, Any] = Field(default_factory=dict)


class LogBatchCreate(BaseModel):
    events: list[LogEventCreate] = Field(min_length=1, max_length=1000)


class LogEventRead(BaseModel):
    id: str
    service: str
    timestamp: datetime
    level: str
    message: str
    anomaly_score: float


class IngestionResponse(BaseModel):
    accepted: int
    indexed: int

