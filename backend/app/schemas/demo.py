from app.schemas.incidents import DashboardSummary


class DemoBootstrapResponse(DashboardSummary):
    acceptedLogs: int
    analyzedEvents: int
    createdIncidents: int

