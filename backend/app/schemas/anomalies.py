from datetime import datetime

from pydantic import BaseModel


class ServiceAnomalyScore(BaseModel):
    service: str
    sample_size: int
    anomaly_score: float
    error_rate: float
    trend: str


class TrendBucket(BaseModel):
    timestamp: datetime
    errors: int
    warnings: int
    anomalies: int


class AnomalyAnalysisResponse(BaseModel):
    services: list[ServiceAnomalyScore]
    trend: list[TrendBucket]

