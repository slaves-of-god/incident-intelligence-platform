import type { DashboardSnapshot, IncidentStatus, Severity } from "@/types/incident";

type Incident = DashboardSnapshot["incidents"][number];

const severityRank: Record<Severity, number> = {
  critical: 4,
  high: 3,
  medium: 2,
  low: 1
};

const statusRank: Record<IncidentStatus, number> = {
  open: 4,
  investigating: 3,
  mitigated: 2,
  resolved: 1
};

export function filterIncidents(
  incidents: Incident[],
  query: string,
  severity: Severity | "all",
  status: IncidentStatus | "all"
) {
  const normalizedQuery = query.trim().toLowerCase();
  return incidents.filter((incident) => {
    const haystack = `${incident.title} ${incident.service} ${incident.status} ${incident.severity}`.toLowerCase();
    const matchesQuery = !normalizedQuery || haystack.includes(normalizedQuery);
    const matchesSeverity = severity === "all" || incident.severity === severity;
    const matchesStatus = status === "all" || incident.status === status;
    return matchesQuery && matchesSeverity && matchesStatus;
  });
}

export function sortIncidentsByRisk(incidents: Incident[]) {
  return [...incidents].sort((left, right) => {
    const severityDelta = severityRank[right.severity] - severityRank[left.severity];
    if (severityDelta !== 0) {
      return severityDelta;
    }
    const statusDelta = statusRank[right.status] - statusRank[left.status];
    if (statusDelta !== 0) {
      return statusDelta;
    }
    return new Date(right.startedAt).getTime() - new Date(left.startedAt).getTime();
  });
}

export function summarizeIncidentTrends(snapshot: DashboardSnapshot) {
  const totalAnomalies = snapshot.trend.reduce((sum, bucket) => sum + bucket.anomalies, 0);
  const totalErrors = snapshot.trend.reduce((sum, bucket) => sum + bucket.errors, 0);
  const riskiestService = [...snapshot.services].sort(
    (left, right) => right.anomalies - left.anomalies || left.health - right.health
  )[0];
  const criticalShare =
    snapshot.activeIncidents === 0
      ? 0
      : Math.round((snapshot.criticalAlerts / snapshot.activeIncidents) * 100);

  return {
    totalAnomalies,
    totalErrors,
    criticalShare,
    riskiestService: riskiestService?.name ?? "n/a"
  };
}

export function buildServiceDependencies(services: DashboardSnapshot["services"]) {
  const knownDependencies: Record<string, string[]> = {
    "checkout-api": ["payments", "identity", "redis-cache"],
    payments: ["payment-gateway", "ledger-db"],
    identity: ["oauth-provider", "user-db"],
    search: ["search-index", "catalog-api"]
  };

  return services.map((service) => ({
    service: service.name,
    status: service.status,
    health: service.health,
    dependencies: knownDependencies[service.name] ?? ["platform-shared"]
  }));
}
