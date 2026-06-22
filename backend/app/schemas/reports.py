from pydantic import BaseModel


class AiSummaryResponse(BaseModel):
    root_cause_hypothesis: str
    suggested_remediation: str
    executive_summary: str


class ReportResponse(BaseModel):
    incident_id: str
    format: str
    content: str

