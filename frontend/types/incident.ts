export type Severity = "critical" | "high" | "medium" | "low";
export type IncidentStatus = "open" | "investigating" | "mitigated" | "resolved";

export interface DashboardSnapshot {
  healthScore: number;
  activeIncidents: number;
  criticalAlerts: number;
  mttrMinutes: number;
  severityDistribution: Array<{ name: string; value: number }>;
  trend: Array<{ time: string; anomalies: number; errors: number }>;
  services: Array<{ name: string; health: number; anomalies: number; status: string }>;
  incidents: Array<{
    id: string;
    title: string;
    severity: Severity;
    status: IncidentStatus;
    service: string;
    startedAt: string;
  }>;
}

export interface IncidentDetail {
  id: string;
  title: string;
  severity: Severity;
  status: IncidentStatus;
  service: string;
  rootCauseHypothesis: string;
  remediation: string;
  executiveSummary: string;
  confidenceScore: number;
  category: string;
  remediationRecommendations: string[];
  evidenceSummary: string;
  timeline: Array<{ time: string; event: string; detail: string }>;
}

export interface DemoBootstrapSnapshot extends DashboardSnapshot {
  acceptedLogs: number;
  analyzedEvents: number;
  createdIncidents: number;
}
